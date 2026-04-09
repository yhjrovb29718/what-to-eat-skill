# 高德地图 API Key 申请教程

## 为什么需要 API Key？

本 Skill 使用高德地图 Web 服务 API：
- **地理编码 API**：将地址转换为坐标
- **POI 搜索 API**：搜索附近的餐厅

这两个 API 都需要 API Key 才能调用。

---

## 申请步骤

### Step 1: 注册账号

访问 [高德开放平台](https://lbs.amap.com/) 并注册账号。

> 💡 支持手机号、邮箱注册，也可使用支付宝扫码快速登录。

### Step 2: 进入控制台

登录后，点击右上角「控制台」进入开发者控制台。

### Step 3: 创建应用

1. 左侧菜单选择「应用管理」→「我的应用」
2. 点击「创建新应用」
3. 填写应用信息：
   - **应用名称**：`今天吃什么`（或任意名称）
   - **应用类型**：选择「出行」或「其他」

### Step 4: 添加 Key

1. 在刚创建的应用下，点击「添加Key」
2. 填写 Key 信息：
   - **服务平台**：⚠️ **必须选择「Web服务」**
   - **Key 名称**：任意名称

3. 点击「提交」，系统会生成一个 Key

### Step 5: 复制 Key

复制生成的 Key，格式类似：`xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx`

---

## 配置 Key

在 Hermes 的配置文件中添加：

```bash
# 编辑 ~/.hermes/.env
echo "AMAP_API_KEY=你的Key" >> ~/.hermes/.env
```

或者在 Hermes Agent 中让 Skill 自动引导配置。

---

## 调用额度

| 认证类型 | 个人开发者 | 企业开发者 |
|---------|-----------|-----------|
| 地理编码 | 5,000 次/天 | 100,000 次/天 |
| POI搜索 | 5,000 次/天 | 100,000 次/天 |

> 💡 个人开发者额度足够日常使用（每次推荐约调用 2 次 API）。

---

## 常见问题

### Q: Key 选择什么服务平台？

**必须选择「Web服务」**，不是「Web端(JS API)」。本 Skill 调用的是 HTTP API，需要 Web 服务类型的 Key。

### Q: 调用失败怎么办？

检查以下项：
1. Key 是否正确配置在 `~/.hermes/.env`
2. Key 类型是否是「Web服务」
3. 是否超出每日调用额度

### Q: 如何查看调用次数？

在高德控制台 → 数据统计 → API调用量统计，可查看每日调用情况。

---

## 相关链接

- [高德开放平台](https://lbs.amap.com/)
- [地理编码 API 文档](https://lbs.amap.com/api/webservice/guide/api/georegeo)
- [POI搜索 API 文档](https://lbs.amap.com/api/webservice/guide/api/search)