# 受限电商平台白名单

版本 6 增加六个已确认的页面依赖，现为 63 个后缀、26 个精确主机名。
最新固件已改为未绑定 MAC 直连；GFW 表只作为下文最初的平台筛选依据，不再用于主动阻断。

版本 5 在下述版本 4 范围上补充 DataDome 验证依赖，现为 63 个后缀、20 个精确主机名。
详见 [Etsy 验证页面修复](etsy-challenge.md)；下文保留首次平台扩展的范围和依据。

2026-12-05，policy.json 版本 4。在版本 3 的亚马逊规则上增加六类平台和已识别的资源依赖。
共增加 25 个后缀和 12 个精确主机名；总计 62 个后缀、18 个精确主机名。
公钥及到期时间不变，amazon.cn 继续排除。

## 筛选依据

本次按当前固件内置 HomeProxy GFW 表筛选；下表主域均在表内。
这是项目的分流分类依据，不代表已经在用户所在地、运营商和时段实测全国封锁状态。
依赖域名为页面、登录或静态资源补充，本身不一定命中 GFW。

| 平台 | 命中项目 GFW 表的主域 | 本次代理范围 |
|---|---|---|
| Etsy | etsy.com | 市场、店铺和帮助页面，以及 etsystatic.com 静态资源 |
| Gumroad | gumroad.com | 数字商品店铺、账户、下载及 gum.co 商品短链接 |
| TikTok Shop | tiktok.com | TikTok、Shop 域名、卖家入口和专用 API/CDN |
| Shopee 台湾站 | shopee.tw | 台湾市场及后台，shopeemobile.com 资源及两个具体服务主机 |
| Rakuten 日本站 | rakuten.co.jp | 日本市场、rakuten.ne.jp 店铺、静态资源和市场帮助主机 |
| Temu | temu.com | 海外站及其页面引用的 static.kwcdn.com |

Amazon 日本站 amazon.co.jp 同样命中项目 GFW 表，版本 3 已包含，继续保留。
Shopify/eBay 主域未命中当前表，本次未据此将它们归为“被 GFW 封锁”或新增代理。

## 匹配边界

启用 Karma 控制后，仅绑定 MAC 代理这些域名；新固件下其他 MAC 访问这些域名走直连。
旧固件的拒绝行为需要通过固件升级修改，不能只更新规则解决。
关闭控制时继续使用 HomeProxy 普通分流。规则有效期仍为 2027-01-01T00:00:00Z。
新版本签名发布后，后台点击“更新远程白名单”，或等待每 30 分钟的定时更新。

后缀匹配覆盖整个域及子域，不能按 HTTPS 网页路径只开放电商功能。
因此 tiktok.com 的视频、直播等也在授权范围内，不能声称仅开放 TikTok Shop 页面。
资源域名也会被代理，并受同一 MAC 授权约束。
共享 CDN 仅添加已确认的具体主机，不放行整个 amazonaws.com、cloudfront.net、
akamaized.net、edgesuite.net、edgekey.net、ibyteimg.com 或 oecstatic.com。
Shopee 的中国站、Rakuten 视频业务及 Facebook/Instagram/Pinterest 全站未新增。

## 来源与验证范围

- [Etsy 官方网站](https://www.etsy.com/)及
  [开店帮助](https://help.etsy.com/hc/en-us/articles/115015672808-How-to-Open-an-Etsy-Shop)：
  确认市场用途，官网页面引用 i.etsystatic.com。
- [Gumroad 官方帮助](https://gumroad.com/help)及[首页](https://gumroad.com/)：
  确认数字商品销售与 assets.gumroad.com 资源。
  [卖家商品页](https://markthomas.gumroad.com/l/pages)引用 gum.co 商品短链接。
- [TikTok Shop 官方入口](https://seller.tiktokglobalshop.com/business)：
  页面引用 seller-us.tiktok.com、seller.tiktok.com、partner.tiktokshop.com、
  lf16-scmcdn.oecstatic.com 和 ttwstatic.com 登录资源。
- [Shopee 台湾官网](https://shopee.tw/)：页面引用 deo.shopeemobile.com、
  faas.shopee.io、order-tools.i.shopee.io。
- [Rakuten 日本官网](https://www.rakuten.co.jp/)：商城及 ichiba.faq.rakuten.net 帮助页。
- [Temu 官网](https://www.temu.com/)：公开页面引用 static.kwcdn.com。
- TikTok、Rakuten、Shopee 的域名依赖另参考
  [v2fly/domain-list-community 固定版本](https://github.com/v2fly/domain-list-community/tree/3b638b55da25c985a89e9e00fe124030dea87eab/data)，
  仅选取相关项，未全量导入平台集团旗下所有服务。
- 本机分类依据：Karma OpenWrt 的
  firmware/vendor/luci-app-homeproxy/root/etc/homeproxy/resources/gfw_list.txt。

验证域名格式、典型主机匹配、相似域名不误放行、共享云根域不放行，以及签名/版本递增。
未在路由器上逐平台登录或付款；第三方登录、支付、验证码及店铺自有域名仍需按实际请求补充。
