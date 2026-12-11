# 鼎盛达机械官网（Hugo）

基于 Hugo 与 `hugo-theme-pico-corp` 构建的制砖机械企业官网，包含中文（默认）和英文两种语言。公司主营砖机生产、销售、安装，以及配套耗材的生产与销售。主题文件已直接纳入仓库，不需要 Git submodule；站点可以整体交给 EdgeOne Pages、Cloudflare Pages 或其他静态托管平台构建。

## 站点内容

- 首页：设备展示、服务流程、客户评价、统计数字、常见问题等区块
- 产品与服务：砖机销售、安装服务、售后耗材、工况解决方案
- 关于我们、联系我们、搜索、分类/标签、法律声明与隐私政策
- 中文站点位于 `content/zh/`，英文站点位于 `content/en/`
- 站点 Logo 使用 `static/images/logo.jpg`，页面顶部直接引用该图片
- 站点配图位于 `assets/images/`，当前使用 `brick-machine.png`（砖机）、`concrete-mixer.png`（搅拌机）和 `brick-baler.png`（砖机打包机）
- 文案中的联系方式仍为示例信息，正式发布前请替换 `hugo.toml` 中的公司信息、联系方式与客户案例

站点区块大多由数据文件驱动，改文字通常不需要改模板：

- `data/home.yaml`、`data/en/home.yaml`：首页主视觉、关于、图集、客户评价等
- `data/faq.yaml`、`data/pricing.yaml`、`data/process.yaml`、`data/stats.yaml`、`data/values.yaml`、`data/timeline.yaml`、`data/testimonials.yaml`：对应区块内容
- `data/authors.yaml`、`data/clients.yaml`：作者与客户信息

联系表单目前只在前端展示，`hugo.toml` 中的 `[params.contactForm] action` 为空；上线时需要接入表单服务或后端接口。

## 目录结构

```text
.
├── archetypes/                 # 新建页面模板
├── assets/images/              # 由 Hugo 处理的图片资源
├── content/
│   ├── zh/                     # 中文页面（默认语言）
│   └── en/                     # 英文页面
├── data/
│   ├── *.yaml                  # 中文站点数据
│   └── en/*.yaml               # 英文站点数据
├── i18n/                       # 界面文案翻译
├── layouts/                    # 项目自定义模板，覆盖主题同名文件
│   └── _partials/
│       ├── lang-data.html      # 按语言读取 data 文件
│       └── sections/           # 首页各区块模板
├── static/                     # 原样复制到输出目录的文件（favicon、IndexNow 密钥等）
│   └── 68be1779e1982584ab3daa8dd4b60c11.txt  # IndexNow 所有权验证文件
├── scripts/
│   └── indexnow_submit.py      # 从 sitemap 提交 URL 到 IndexNow
├── themes/
│   └── hugo-theme-pico-corp/   # 已内置的主题源码
├── public/                     # Hugo 构建产物，由构建命令生成，请勿手动编辑
├── hugo.toml                   # 站点配置：域名、导航、语言、主题参数
└── README.md
```

项目内置了 `layouts/_partials/lang-data.html`，模板通过 `site.Data` 读取当前语言的数据。这样写是为了兼容 EdgeOne 当前使用的 Hugo 0.147.5。

## 本地运行

项目自带 Hugo 可执行文件 `.hugo-bin/hugo.exe`，无需额外安装。

在 PowerShell 中：

```powershell
# 启动本地预览，默认 http://localhost:1313
.\.hugo-bin\hugo.exe server --gc --cleanDestinationDir

# 只构建一次，产物输出到 public/
.\.hugo-bin\hugo.exe --gc --cleanDestinationDir
```

在 Git Bash 中：

```bash
./.hugo-bin/hugo.exe server --gc --cleanDestinationDir
./.hugo-bin/hugo.exe --gc --cleanDestinationDir
```

如果已经把 Hugo 加入 PATH，也可以直接执行 `hugo server` 和 `hugo`。建议使用 Extended 版本，以便完整支持图片处理。

## 部署到 EdgeOne Pages

### 1. 准备仓库

```bash
git clone https://github.com/Smile-wa/Company.git
cd Company
```

修改 `hugo.toml` 顶部的 `baseURL`。使用自定义域名时写成完整地址并保留结尾斜杠，例如：

```toml
baseURL = 'https://example.com/'
```

如果部署在平台分配的子路径下，也需要写完整地址。根目录部署可以保留当前的 `/`，但正式站点建议写绝对地址，利于生成正确的 sitemap 和分享链接。

同时检查 `[params]`、`[params.address]` 以及 `[languages.en.params]` 中的公司名、电话、邮箱和地址，确认无误后提交：

```bash
git add hugo.toml
git commit -m "更新站点配置"
git push origin main
```

### 2. 在 EdgeOne 创建项目

1. 登录 EdgeOne 控制台，进入 **Pages** 服务。
2. 选择 **新建项目 / 导入 Git 仓库**，授权并选择 `Smile-wa/Company` 仓库。
3. 构建配置填写：
   - 框架预设：Hugo（若无对应预设，选择“静态站点”）
   - 构建命令：`hugo`
   - 输出目录：`public`
   - 构建目录：仓库根目录
4. EdgeOne 当前提供 Hugo 0.147.5；项目模板已针对该版本做过兼容处理，不需要额外指定版本。
5. 点击部署，等待构建完成。构建日志里出现 `Start building sites` 并且没有 `ERROR` 即为成功。

### 3. 绑定域名

部署完成后，在 EdgeOne 项目设置中添加自定义域名，并按提示配置 DNS 解析。若使用了自定义域名，请回到 `hugo.toml` 把 `baseURL` 改成该域名并重新推送，触发一次新的构建。

## 部署到其他平台

构建配置与 EdgeOne 相同：构建命令 `hugo`，输出目录 `public`。

- Cloudflare Pages：构建命令 `hugo`，输出目录 `public`
- GitHub Actions：构建后把 `public/` 作为 Pages 产物上传
- 自建服务器：执行 `hugo --gc --cleanDestinationDir`，然后把 `public/` 目录发布到 Web 服务器

## 搜索引擎收录

### IndexNow

项目已按 IndexNow 协议在站点根目录放置密钥文件 `static/68be1779e1982584ab3daa8dd4b60c11.txt`，文件名与文件内容一致。部署后访问 `https://你的域名/68be1779e1982584ab3daa8dd4b60c11.txt`，能看到同一串 key 即表示所有权验证通过。

内容更新后，先构建，再提交 URL：

```bash
python scripts/indexnow_submit.py --site-url https://你的域名
```

脚本会读取 `public/**/sitemap.xml`，去重后通过 POST 一次性提交给 `https://api.indexnow.org/indexnow`（单次最多 10000 个 URL）。也可以用环境变量传入站点地址：

```bash
SITE_URL=https://你的域名 python scripts/indexnow_submit.py
```

如果只需要提交单个页面，也可以直接访问：

```text
https://api.indexnow.org/indexnow?url=https://你的域名/页面地址/&key=68be1779e1982584ab3daa8dd4b60c11
```

HTTP 200 表示已接收，首次提交可能返回 202，表示正在验证密钥。

### Google 搜索

站点已启用 Hugo 默认的 `robots.txt` 与 `sitemap.xml`，`robots.txt` 中声明了 Sitemap 地址。部署到 Google Search Console 的步骤：

1. 在 Google Search Console 中添加资源（域名资源或网址前缀资源）。
2. 选择“HTML 标记”验证方式，复制 Google 给出的验证串（`<meta name="google-site-verification" content="...">` 中 `content` 的值）。
3. 把验证串填入 `hugo.toml`：
   - `[params.seo]` 下的 `googleSiteVerification`
   - `[languages.en.params.seo]` 下的 `googleSiteVerification`（中英文都填同一个值）
4. 重新构建并部署，然后在 Search Console 中点击“验证”。
5. 验证通过后，在“站点地图”中提交 `sitemap.xml`。

主题模板会在 `<head>` 中输出对应的 meta 标记；验证串留空时不会输出。

## 常见问题

**构建报错 `can't evaluate field Data in type interface {}`**

说明模板使用了 `hugo.Data`，但当前 Hugo 版本没有该字段。项目已统一改为 `site.Data`，兼容 EdgeOne 的 Hugo 0.147.5。如果手动改动模板时又引入 `hugo.Data`，请改回 `site.Data`。Hugo 0.156 之后 `site.Data` 会提示弃用，但仍可正常构建；若将来平台升级并移除 `site.Data`，再按提示改回 `hugo.Data`。

**本地构建成功，线上内容没更新**

确认代码已推送到部署平台连接的分支，并检查平台是否重新触发了构建。`public/` 是生成目录，不要直接修改后提交。

**中文页面正常，英文页面缺少内容**

检查 `content/en/` 下是否有对应页面，以及 `data/en/` 下是否有同名数据文件。语言映射配置在 `hugo.toml` 的 `[languages]` 节点。
