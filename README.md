# Jessica Guo 作品集网站

网址（开启 GitHub Pages 后）：https://zzheng33.github.io/portfolio_jessie/

网站用 GitHub Pages 自带的 Jekyll 生成，不需要安装任何东西，改完文件提交到 GitHub，一两分钟后网站就会自动更新。

## 添加一个新作品

1. 进入 `projects/` 文件夹，复制任意一个作品文件夹（比如 `north-coffee`），改成新名字。
   名字只用英文小写字母、数字和短横线，比如 `spring-poster`，它会成为网址的一部分。
2. 打开新文件夹里的 `index.md`，修改最上面两条 `---` 之间的信息：
   ```
   title: "作品标题"
   category: "作品类型，例如 Poster / Branding"
   client: "客户名（不需要可以删掉这一行）"
   year: 2025
   order: 1        # 首页排序，数字越小越靠前
   ```
   第二条 `---` 下面写作品介绍，空一行就是新段落。
3. 放图片：
   - `cover.jpg`：首页网格里显示的封面（建议横图 4:3，会自动裁切）。
   - `01.jpg`、`02.jpg`、`03.jpg`……：作品页里从上到下展示的图，按文件名顺序排列，数量不限。
   - 支持 jpg / png / webp / gif。
4. 删除旧的占位图片，提交即可。

在 GitHub 网页上也能完成以上操作：进入文件夹 → Add file → Upload files。

## 删除作品
删除对应的 `projects/作品名/` 整个文件夹。

## 修改名字、邮箱、介绍
- 名字、一句话介绍、邮箱、城市、Instagram：`_config.yml`
- 关于页的文字：`about.md`
- 关于页照片：替换 `assets/portrait.jpg`（建议竖图 4:5）

## 图片大小
网页上的图片最长边 2000 像素左右就足够清晰，单张最好在 500KB 以内，网页打开才快。
可以用 https://squoosh.app 在线压缩，或者用 `tools/optimize_images.py` 批量压缩。

## 本地预览（可选）
安装 Ruby 和 Jekyll 后，在这个文件夹运行 `jekyll serve`，打开 http://localhost:4000/portfolio_jessie/
