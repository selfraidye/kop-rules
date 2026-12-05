# Etsy 验证页面与主站使用同一代理出口

后续策略已调整：新固件下未绑定 MAC 走直连。下文“未绑定拒绝”的测试结果描述版本 5
发布时的旧固件行为；DataDome 依赖及绑定设备同出口修复继续有效。

2026-12-05，规则版本 5。修复版本 4 遗漏 Etsy 的 DataDome 验证依赖。

## 原因和修改

Etsy 的 403 响应加载 ct.captcha-delivery.com 脚本，并指定 geo.captcha-delivery.com
验证页面。地址栏仍可能显示 etsy.com，但验证内容由另一个域名的 iframe 提供。
版本 4 只包含 Etsy 及其静态资源，DataDome 域名会按普通流量直连，导致验证服务看到
本地出口，而 Etsy 主站使用代理出口。

版本 5 新增：

- suffixes：captcha-delivery.com，覆盖 ct、geo 及服务方新增的验证页面子域。
- domains：js.datadome.co、api-js.datadome.co，分别用于官方客户端脚本和验证信号 API。

这些请求与 Etsy 主站使用同一个 HomeProxy main-out，且同样要求绑定 MAC。
普通流量仍直连；未新增其他验证码平台或整个 datadome.co 后缀。
由于验证服务由多个网站共用，其上述端点在其他网站中使用时也会遵循此 MAC/代理规则。
这是修正请求出口，不会自动完成验证码，也不保证网站接受代理出口的信誉。

## 应用

1. 后台点击“更新远程白名单”，确认版本 5、规则有效、MAC 绑定正确且控制已开启。
2. 关闭 Etsy 标签并完全退出浏览器，再重新打开，避免复用更新前的连接。
3. 再次访问 Etsy；如出现验证页面，显示的出口应与节点出口一致。
   若仍显示本地公网 IP，需要继续检查该请求的域名、协议及浏览器/路由器缓存路径。

无需重新刷固件。规则公钥和有效期不变。

## 证据与范围

- 实际抓取 Etsy 首页和 signin 的 403 响应，均引用上述 ct/geo 验证域名。
  未保存用户截图中的公网 IP、验证标识或账号信息。
- [DataDome 官方 JavaScript 集成](https://docs.datadome.co/docs/javascript-tag)
  列出 js.datadome.co、api-js.datadome.co、ct.captcha-delivery.com 和验证 iframe 域名。
- [官方验证端点变更说明](https://docs.datadome.co/changelog/last-call-on-required-change-for-users-of-csp-directive-frame-src)
  要求允许 *.captcha-delivery.com，不能只依赖固定的 geo 主机。
- [官方响应页说明](https://docs.datadome.co/docs/response-page-custom-javascript)
  说明主站被拦截后在 DataDome iframe 加载验证内容。
- 使用 CR660x r5 成品 MIPS 后端读取实际签名规则，生成配置，在独立网络命名空间中
  运行真实 sing-box 与 nftables，以不同标识响应区分代理和直连出口。
- 同一组 12 项测试：版本 4 下 8 项失败、4 项通过，确认验证域名直连；
  版本 5 下全部通过，覆盖绑定/未绑定 MAC、Etsy/四个验证主机、普通域名和相似域名。
- 此验证覆盖 DNS 与透明 TCP 出口，不是用户浏览器的完整验证码/登录验收。
  尚无路由器 SSH，未认定浏览器旧缓存、IPv6、QUIC 或网站风控问题全部排除。
