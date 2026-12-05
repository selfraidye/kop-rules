# 亚马逊电商白名单

2026-12-05：版本 3，6 个精确主机名、37 个域名后缀。已替换最初的 example.com 示例。
有效期沿用 2027-01-01T00:00:00Z，届时应更新 expires 并递增 version 后重新签名。

## 覆盖范围

| 用途 | 代表域名 |
|---|---|
| 各地区购物与卖家后台 | amazon.com、amazon.co.uk、amazon.de、amazon.co.jp 等 |
| 美国卖家/供应商/广告后台 | sellercentral.amazon.com、vendorcentral.amazon.com、advertising.amazon.com |
| 销售伙伴 API | sellingpartnerapi-na.amazon.com、sellingpartnerapi-eu.amazon.com |
| 图片、页面脚本和样式 | media-amazon.com、images-amazon.com、ssl-images-amazon.com |
| 广告资源 | amazon-adsystem.com |
| Amazon Pay | amazonpay.com、amazonpay.in、payments-amazon.com、pay-api.amazon.eu |
| 官方短链接和联盟服务 | amzn.to、amzn.com、amzn.asia、associates-amazon.com |

后缀规则包含本域和全部子域。例如 amazon.com 已包含表中的美国卖家、供应商、广告和 API
主机，无需逐个重复添加。也因此同一后缀下的其他 Amazon 服务可能匹配；这不是按网页路径
限制用途的规则。固定 GitHub 由固件提供，未写入本文件。

全球站点按 Amazon 全球销售页面核对，包含美国、加拿大、墨西哥、巴西、英国、德国、法国、
意大利、西班牙、荷兰、瑞典、波兰、比利时、爱尔兰、日本、印度、澳大利亚、新加坡、
阿联酋、沙特、埃及及南非。完整清单以 policy.json 为准。
amazon.cn 已移出白名单，gs.amazon.cn 也不再匹配代理规则；按当前内置 GFW 表正常直连。

没有加入 amazonaws.com 或 cloudfront.net 的通用后缀；这些平台还托管大量非 Amazon
电商网站。也未额外列入 Prime Video、Twitch、IMDb 或第三方 ERP/选品工具。
若具体卖家功能使用独立 S3/CDN 域名，需按实际请求补充精确主机名。

## 依据与验证

- [Amazon 全球销售及卖家站点](https://sell.amazon.com/global-selling)
- [Amazon Pay 按钮集成及静态资源](https://developer.amazon.com/docs/amazon-pay-checkout/add-the-amazon-pay-button.html)
- [域名分组参考](https://github.com/v2fly/domain-list-community/blob/master/data/amazon)：
  仅挑选电商相关条目，没有整组导入其 AWS/视频等依赖。

本地已验证域名格式、典型后台/图片/支付主机匹配、共享云平台不被整域放行及 Ed25519 签名。
尚未在路由器登录实际 Amazon 店铺逐项验收。
