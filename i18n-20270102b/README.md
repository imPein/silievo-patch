# SiliEvo 中英文上线 · 2027-01-02b（含 iOS 修复后的最新网页静态页）

本包内容与 2027-01-02 首批部署包一致，只更新了 `apps/web/dist` 的四个静态页面（AI 时间轴样张、新手指南、测一测、时间轴样张）以及两份用于构建核对的快照。目标目录 `/opt/silievo`。与首批相同：只装代码、Web dist 和缓存种子，服务器现场重算缺口并翻译，不覆盖线上新闻与状态数据。

| 文件 | 字节 | SHA-256 |
| --- | ---: | --- |
| silievo-i18n-deploy-20270102b.tar.gz | 95,514,031 | `291b783a82b59f4d31493278f47868deced779414f7e541aa7ae3be4c26ec132` |
| apps/web/dist/index.html | 573,567 | `12bde501f7ce91cb1832723ef4c558d5a93c6171c38e88e2fb9ce55978c1a440` |
| apps/web/dist/AI时间轴-样张.html | — | `ec42b54b8b22de50f669ab37a47bb6c517db303d57e07ebb518735d6d5fe042e` |
| apps/web/dist/研究/进化观察/新手指南/index.html | — | `d3081eb3d35caca7d460a18027716f430b2b7a39e8b360b4138aee290d85e966` |
| apps/web/dist/研究/进化观察/测一测/index.html | — | `5d2f5ca95533aac098e2b8575df576b146942f8d9ba385be21b86ac823ffc3e4` |
| apps/web/dist/研究/进化观察/时间轴样张/index.html | — | `ba3e2bfd885ee54c69579eb6ad26884cbd81a156de325d0d3067555e2254ab11` |

## 获取与解包

包已切成 6 卷、每卷 18 MB，放在 gcore/jsDelivr 可下载的仓库目录。ECS Workbench 可联网时直接执行：

```bash
set -euo pipefail
rm -rf /tmp/i18n2 && mkdir -p /tmp/i18n2 && cd /tmp/i18n2
for i in 0 1 2 3 4 5; do
  curl -fL --retry 3 --connect-timeout 20 -o part-$i \
    "https://gcore.jsdelivr.net/gh/imPein/silievo-patch@main/i18n-20270102b/part-$i"
done
cat part-* > /tmp/silievo-i18n-deploy-20270102b.tar.gz
printf '%s  %s\n' 291b783a82b59f4d31493278f47868deced779414f7e541aa7ae3be4c26ec132 /tmp/silievo-i18n-deploy-20270102b.tar.gz | sha256sum -c -
```

若 Workbench 不能直接下载，可先用本机浏览器从上述 6 个地址下载到本机，再通过 Workbench 文件上传把合并后的 tar 上传到 `/tmp/silievo-i18n-deploy-20270102b.tar.gz`（本机合并包位于 `/tmp/silievo-i18n-deploy-20270102b/silievo-i18n-deploy-20270102b.tar.gz`）。

## 1. 解包、备份、安装

```bash
sudo bash <<'ROOT'
set -euo pipefail
A=/tmp/silievo-i18n-deploy-20270102b.tar.gz
S=/opt/silievo-i18n-20270102b
cd /opt/silievo
df -h /opt
systemctl is-active silievo-api.service
systemctl is-active silievo-scheduler.service || true
nginx -t
printf '%s  %s\n' 291b783a82b59f4d31493278f47868deced779414f7e541aa7ae3be4c26ec132 "$A" | sha256sum -c -
mkdir -m 700 "$S"
tar --no-same-owner -xzf "$A" -C "$S"
bash "$S/ops/deploy_i18n.sh" prepare
bash "$S/ops/deploy_i18n.sh" install
ROOT
```

## 2. 翻译缺口

```bash
sudo bash /opt/silievo-i18n-20270102b/ops/deploy_i18n.sh translate --workers 2 --batch-size 10 --attempts 3
```

只要有剩余缺译，该命令会返回 1；确认没有仍在执行的任务后原样重跑即可。

## 3. 重新导出、切换 Web、重启和验收

```bash
sudo bash <<'ROOT'
set -euo pipefail
cd /opt/silievo
S=/opt/silievo-i18n-20270102b
bash "$S/ops/deploy_i18n.sh" publish
systemctl is-active silievo-api.service
systemctl is-active silievo-scheduler.service || true
curl -fsS http://127.0.0.1:38725/v1/reader -o /dev/null
bash "$S/ops/deploy_i18n.sh" verify
for url in /v1/reader /v1/observations /snapshots/brief.json /snapshots/feed.json '/?lang=en'; do
  curl -fsS --compressed --max-time 90 -o /dev/null -w '%{http_code} %{size_download} %{url_effective}\n' "https://huixilab.com$url"
done
ROOT
```

以 `verify` 输出 `OK <asOf> <issueDate> <works> <banners>` 为准。发布后请把该行输出发回；我会复核线上英文、静态页（无返回箭头、无「样张 v0.3.1」）以及 iPhone 真机上的最终页面。

避开北京时间 06:00 早报窗口，操作期间暂停后台手工改稿、改 Banner 及手工抓取。故障排查与回滚见 `ops/deploy_i18n.sh` 同名子命令及原部署文档。
