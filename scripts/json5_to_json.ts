import { readdir, readFile, writeFile } from "fs/promises";
import JSON5 from "json5";
json5_to_json();
async function json5_to_json() {
  const files = (await readdir("./vendors", { recursive: true })).filter((name, _, __) =>
    name.endsWith(".json"),
  );
  let fixedFileCounter: number = 0;
  for (const file of files) {
    const raw = (await readFile("./vendors/" + file)).toString();
    let content;
    try {
      content = JSON.parse(raw);
    } catch {
      try {
        content = JSON5.parse(raw);
      } catch {
        console.log(`${file} is neither valid json nor valid json5`);
        continue;
      }
    }
    // writeFile("./vendors/" + file, JSON.stringify(content, null, "  "));
    fixedFileCounter += 1;
  }
  console.log(`fixed ${fixedFileCounter}`);
}
