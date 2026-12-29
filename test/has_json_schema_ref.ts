import { readdir, readFile } from "fs/promises";

const MISSING_SCHEMA_FIELD = 'missing top level schema field "$schema"';
function WRONG_SCHEMA_VALUE(expected: string, got: string) {
  return `wrong schema specified. Expected: ${expected}, got: ${got}`;
}
const CORRECT_SCHEMA = "The json file points to the correct schema";

testForJsonSchemasInVendors("../../../schemas/decode-test.schema.json", (path) => {
  try {
    return path[1] == "codecs" && path[2].startsWith("test_decode") && path[2].endsWith(".json");
  } catch {
    return false;
  }
});
testForJsonSchemasInVendors("../../../schemas/encode-test.schema.json", (path) => {
  try {
    return path[1] == "codecs" && path[2].startsWith("test_decode") && path[2].endsWith(".json");
  } catch {
    return false;
  }
});
async function testForJsonSchemasInVendors(
  schemaPath: string,
  filterFunc: (path: string[]) => boolean,
) {
  const files = (await readdir("./vendors", { recursive: true })).filter((name, _, __) => {
    const path = name.split(/[\/\\]/);

    console.log(path);
    return filterFunc(path);
  });
  console.log(files);
  const result: { file: string; valid: boolean; msg: string }[] = [];
  for (const file of files) {
    const raw = await readFile("./vendors/" + file);
    const content = JSON.parse(raw.toString());
    if ("$schema" in content === false) {
      console.log(
        result[
          result.push({
            file: file,
            valid: false,
            msg: MISSING_SCHEMA_FIELD,
          }) - 1
        ],
      );
    } else if (content["$schema"] !== schemaPath) {
      console.log(
        result[
          result.push({
            file: file,
            valid: false,
            msg: WRONG_SCHEMA_VALUE(schemaPath, content["$schema"]),
          }) - 1
        ],
      );
    } else {
      console.log(
        result[
          result.push({
            file: file,
            valid: true,
            msg: CORRECT_SCHEMA,
          }) - 1
        ],
      );
    }
  }
}
