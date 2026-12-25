const assert = require("node:assert/strict");
const { readFileSync } = require("node:fs");
const { test } = require("node:test");
const { compileFunction } = require("node:vm");
const ts = require("typescript");
const source = readFileSync(`${__dirname}/rara-handoff.flow.ts`, "utf8");
const { outputText } = ts.transpileModule(source, {
  compilerOptions: { module: ts.ModuleKind.CommonJS, target: ts.ScriptTarget.ES2022 },
});
const loaded = { exports: {} };
const identity = (definition) => definition;
compileFunction(outputText, ["require", "module", "exports"])(
  (id) =>
    id === "acpx/flows" ? { acp: identity, compute: identity, defineFlow: identity } : require(id),
  loaded,
  loaded.exports,
);
const flow = loaded.exports.default;
const validate = (input) => flow.nodes.validate.run({ input });
const rejects = (input) =>
  assert.throws(() => validate(input), { message: "Invalid RaRa proposal" });
const valid = {
  repository: "footloose9/ACPX",
  target_revision: "a".repeat(40),
  candidate_revision: "b".repeat(40),
  work_key: "c".repeat(64),
  authority: "proposal",
  source_mutation_authorized: false,
};
void test("copies valid proposals and preserves advisory authority", () => {
  for (const input of [valid, Object.assign(Object.create(null), valid)]) {
    const proposal = validate(input);
    assert.deepEqual(proposal, valid);
    assert.notStrictEqual(proposal, input);
    assert.equal(
      flow.nodes.finalize.run({
        outputs: { validate: proposal, review: { mutation_authorized: true } },
      }).mutation_authorized,
      false,
    );
  }
});
void test("rejects malformed proposals without invoking hooks", () => {
  for (const input of [
    null,
    undefined,
    false,
    1,
    JSON.stringify(valid),
    Object.assign([], valid),
    Object.create(valid),
    { ...valid, extra: true },
    { ...valid, [Symbol("extra")]: true },
  ]) {
    rejects(input);
  }
  rejects(
    Object.defineProperty({ ...valid }, "repository", {
      get() {
        return assert.fail("getter executed");
      },
    }),
  );
  rejects(
    new Proxy(valid, {
      getPrototypeOf() {
        assert.fail("proxy trap executed");
      },
    }),
  );
  for (const key of ["repository", "target_revision", "candidate_revision", "work_key"]) {
    rejects({ ...valid, [key]: [valid[key]] });
    rejects({ ...valid, [key]: valid[key] + "\n" });
  }
  rejects({ ...valid, source_mutation_authorized: true });
  rejects({ ...valid, authority: "approved" });
});
