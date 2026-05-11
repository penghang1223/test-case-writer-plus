## 第一步 生成所有依赖文件  licenses.all.json

npx license-checker --json > licenses.all.json

## 第二步 过滤非MIT，Apache，BSD依赖

node -e "const fs=require('fs'); const f='licenses.all.json'; const data=JSON.parse(fs.readFileSync(f,'utf8')); const allow=new Set(['MIT','Apache-2.0','Apache 2.0','Apache License 2.0','BSD','BSD-2-Clause','BSD-3-Clause']); const out=Object.entries(data).map(([pkg,info])=>({package:pkg,licenses:String(info.licenses||'').trim(),repository:info.repository||'',licenseFile:info.licenseFile||'',path:info.path||''})).filter(r=>!allow.has(r.licenses)); fs.writeFileSync('licenses.not_apache_bsd_mit.json',JSON.stringify(out,null,2),'utf8'); console.log('DONE',out.length);"

### 第三步 生成csv

const fs = require('fs')

const inFile = 'licenses.all.json'

const outJson = 'licenses.not_apache_bsd_mit.json'

const outCsv = 'licenses.not_apache_bsd_mit.csv'

const data = JSON.parse(fs.readFileSync(inFile, 'utf8'))

const allow = new Set([

    'MIT',

    'Apache-2.0',

    'Apache 2.0',

    'Apache License 2.0',

    'BSD',

    'BSD-2-Clause',

    'BSD-3-Clause'

])

const esc = (v) =>

    "${String(v ?? '').replace(/"/g, '""').replace(/\r?\n/g, ' ')}"

const rows = Object.entries(data)

    .map(([pkg, info]) => ({

        package: pkg,

        licenses: String(info.licenses || '').trim(),

        repository: info.repository || '',

        publisher: info.publisher || '',

        email: info.email || '',

        url: info.url || '',

        licenseFile: info.licenseFile || '',

        path: info.path || ''

    }))

    .filter((r) => !allow.has(r.licenses))

fs.writeFileSync(outJson, JSON.stringify(rows, null, 2), 'utf8')

const header = [

    'package',

    'licenses',

    'repository',

    'publisher',

    'email',

    'url',

    'licenseFile',

    'path'

]

const csv = [

    header.join(','),

    ...rows.map((r) => header.map((k) => esc(r[k])).join(','))

].join('\n')

fs.writeFileSync(outCsv, csv, 'utf8')

console.log('DONE', rows.length)

console.log('JSON ->', outJson)

console.log('CSV  ->', outCsv)

