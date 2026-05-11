## 本地打 tag

### 注：当前根目录需要有 package-transfer.exe 文件

### 注：sh脚本需要在，项目的根目录下，打开 git Bash Here 控制台执行

### 注：运行 sh -x tag.package.sh 命令后需要等待 npm run production 执行完成生成 dist 文件包

#### 1、在 Jenkins 执行打tag获得tag号：打tag

#### 2、打包：sh -x tag.package.sh

#### 3、检查 dist 打包文件（是否正常预生成文件），文件正确

#### 4、上传：sh -x tag.transfer.sh

#### 5、发版：拿到第一步打出来的tag号进行 发版

