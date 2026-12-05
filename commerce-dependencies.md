# 电商验证与页面依赖（版本 6）

2026-12-05。在版本 5 基础上新增六个精确主机，不增加共享云/CDN 的整域后缀。
已有 Amazon、Etsy/DataDome、Gumroad、Shopee、Temu 及其他平台规则保留。

| 平台 | 新增主机 | 公开页面中的用途 |
|---|---|---|
| Rakuten | challenger.api.global.rakuten.com | 登录页验证服务 |
| Rakuten | m1.openfpcdn.io | 登录页引用的设备识别脚本服务 |
| TikTok Shop | lf-gs-frontend-cn.fanchenstatic.com | 跨境卖家入口脚本 |
| TikTok Shop | sf-gs-frontend-sg.fanchenstatic.com | 跨境卖家入口脚本 |
| TikTok Shop | lf16-oversea.goofy-cdn.com | 卖家页资源地址 |
| TikTok Shop | starling-oversea.byteoversea.com | 卖家页语言资源地址 |

来源为实际抓取的 [Rakuten 登录页](https://grp01.id.rakuten.co.jp/rms/nid/login)、
[TikTok 跨境卖家入口](https://seller.tiktokglobalshop.com/)和
[TikTok 美国卖家入口](https://seller-us.tiktok.com/)公开 HTML。
Shopee 页面可见的 captcha 资源由现有 shopeemobile.com/faas.shopee.io 规则覆盖。
Gumroad、Temu 的公开页面未给出新的独立验证码域名；这不代表所有登录/交易挑战已覆盖。
Amazon 的通用 signin 请求返回 404，未据此宣称真实登录链已验证。

这些服务在规则中与平台主站一样走 main-out，因此绑定设备不会将已知验证请求混到直连出口。
仍需用户按正常流程完成人机验证；不是验证码自动化或验证绕过功能。
平台可能根据账户、地区、操作和风控动态加载更多服务，本次未进行各平台账号登录或付款。

新固件中，仅绑定 MAC 且命中有效白名单/固定 GitHub 使用代理；
其他 MAC 即使命中也走直连，其他国内外域名同样直连。
绑定设备的白名单授权过期时仍停止代理，未绑定设备不因此被拒绝。
启用新行为需要升级固件，规则版本 6 自身只补充域名。
