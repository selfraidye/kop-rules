# kop-rules

供 Karma 路由器获取的签名白名单。日常只编辑 `policy.json`；GitHub Actions 自动签名并提交
`rules.json`。不要手动改 rules.json 的 payload/signature。

## 首次启用

1. 将初始化包内的文件放在此仓库根目录，包括 `.github/workflows/publish-rules.yml`。
2. 打开仓库 Settings → Secrets and variables → Actions → New repository secret。
   名称填写 `RULES_SIGNING_KEY`，值粘贴运维电脑 `private/rules-signing.pem` 的完整内容，
   包含 BEGIN/END 行。私钥只放在 Actions Secret 中，绝不提交成仓库文件。
3. 在 Actions → Publish signed rules → Run workflow，选择 main 运行一次。
   工作流需要向 main 提交 rules.json；本配置只声明 contents: write 权限。
4. 路由器公钥填写 `public-key.txt` 的整行内容。更新地址：

   ```text
   https://raw.githubusercontent.com/selfraidye/kop-rules/main/rules.json
   ```

当前规则沿用已有公钥，不需要换路由器密钥。版本为 6，包含亚马逊、Etsy、Gumroad、
TikTok Shop、Shopee 台湾站、Rakuten 日本站和 Temu，以及 Etsy 的 DataDome 验证依赖，
共 26 个精确主机名、63 个域名后缀。有效期到 2027-01-01 00:00 UTC（北京时间 08:00）。覆盖范围见
[亚马逊说明](amazon-commerce.md)和[受限电商平台说明](restricted-commerce.md)。
`rules.json` 是对应的签名输出。CR660x r5 已预填本仓库公钥和地址，无需重新刷机。
版本 5 修正验证码请求直连，更新后退出并重新打开浏览器，避免复用更新前的连接。
具体原因及验证范围见 [Etsy 验证页面修复](etsy-challenge.md)。
版本 6 补充 Rakuten 验证和 TikTok 卖家页面依赖，见 [页面依赖](commerce-dependencies.md)。
最新固件仅为绑定 MAC 的白名单/GitHub 流量使用代理；未绑定设备和其他域名直连。
这项分流行为需要升级固件，单独更新 rules.json 不会改变旧固件的拒绝逻辑。

## 日常在 GitHub 编辑

打开 policy.json → 点击铅笔 → 修改域名和有效期 → version 加 1 → Commit changes。
Actions 绿色通过后，等待路由器定时更新，或在后台点击“更新远程白名单”。

```json
{
    "version": 7,
    "expires": "2027-01-01T00:00:00Z",
    "mode": "whitelist",
    "domains": ["api.example.com"],
    "suffixes": ["example.org"],
    "china_cidrs": [],
    "blocked_dns": []
}
```

`domains` 精确匹配；`suffixes` 包含本域及全部子域。使用小写域名，不写 URL、端口或星号。
每次修改都增加 version；expires 使用未来 UTC 时间。工作流不会自动延长到期时间。
GitHub 已由固件固定内置，不必写进这里。已签名规则无需再次刷机即可更新。

如果 Actions 显示缺少 secret，完成首次启用第 2 步再重新运行。
如果显示 Increase version，增加 policy.json 的 version 后提交。
坏签名、旧版本和过期规则不会替换路由器已有规则。规则失败时请检查 Actions 日志，
不要把私钥粘贴到 Issue、评论或日志中。

只有能修改此仓库工作流的人才能管理自动签名；请仅给运维人员写权限。
