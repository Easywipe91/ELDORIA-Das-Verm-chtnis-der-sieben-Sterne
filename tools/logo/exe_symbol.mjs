// Setzt Symbol und Namen in die Windows-Vorlage von Godot, damit der Export die Exe mit Logo baut.
// npm i resedit@1; node exe_symbol.mjs <vorlage.exe> <ausgabe.exe> <icon.ico>
import fs from "fs"; import {createRequire} from "module"; const ResEdit=createRequire(process.cwd()+"/")("resedit");
const [,,ein,aus,ico]=process.argv; const exe=ResEdit.NtExecutable.from(fs.readFileSync(ein),{ignoreCert:true}); const res=ResEdit.NtExecutableResource.from(exe);
const icons=ResEdit.Data.IconFile.from(fs.readFileSync(ico)).icons.map(x=>x.data); const g=ResEdit.Resource.IconGroupEntry.fromEntries(res.entries); console.log("Gruppen",g.map(x=>[x.id,x.lang]));
for(const x of g.length?g:[{id:1,lang:1033}]) ResEdit.Resource.IconGroupEntry.replaceIconsForResource(res.entries,x.id,x.lang,icons);
const v=ResEdit.Resource.VersionInfo.fromEntries(res.entries); for(const q of v){for(const l of q.getAllLanguagesForStringValues()) q.setStringValues(l,{ProductName:"ELDORIA",FileDescription:"ELDORIA – Das Vermächtnis der sieben Sterne",InternalName:"ELDORIA",OriginalFilename:"ELDORIA.exe",CompanyName:"Easywipe91"}); q.outputToResourceEntries(res.entries)}
res.outputResource(exe); fs.writeFileSync(aus,Buffer.from(exe.generate()));
