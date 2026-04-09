# 🍽️ What to Eat Skill

> **AI 餐厅推荐助手** - 根据位置搜索附近餐厅，智能推荐"今天吃什么"

一个通用的 AI Agent Skill，通过高德地图 API 搜索附近餐厅，并根据用户偏好智能推荐。可在任何支持 Skill 机制的 AI Agent 中使用。

## ✨ 特点

- 🎯 **精准推荐**：每次精选 3 家，不让你陷入选择困难
- 💬 **交互式引导**：先问需求再推荐，不瞎猜
- 📝 **推荐理由**：每家都写清楚为什么推荐
- 🔒 **隐私安全**：API Key 用户自行配置，不硬编码
- 💾 **偏好记忆**：记住你的偏好，下次更懂你

## 🤖 兼容的 Agent

本 Skill 可用于任何支持以下机制的 AI Agent：

- 加载 Skill 文件（SKILL.md 格式）
- 执行 Python 代码（execute_code 工具）
- 读取环境变量配置

**已知兼容：**
- [Hermes Agent](https://github.com/yhjrovb29718/Haguaiyu)
- 其他支持 Skill 加载的 Agent（欢迎补充）

## 📦 安装

### 通用方式

将 `SKILL.md` 放入你使用的 Agent 的 Skills 目录：

```bash
# 目录结构示例
skills/
└── leisure/
    └── what-to-eat-today/
        └── SKILL.md
```

### Hermes Agent 安装

```bash
cd ~/.hermes/skills/leisure/
git clone https://github.com/yhjrovb29718/what-to-eat-skill.git what-to-eat-today
```

### 其他 Agent

参考你使用的 Agent 文档，将 `SKILL.md` 放入对应的 Skills 目录。

## ⚙️ 配置

### 首次使用

Skill 会检测是否配置了高德 API Key，如果没有会引导你配置：

```
🍽️ 欢迎使用「今天吃什么」推荐助手！

检测到尚未配置高德地图 API Key，请按以下步骤配置：

1. 访问高德开放平台：https://lbs.amap.com/
2. 注册账号 → 控制台 → 应用管理 → 创建新应用
3. 添加 Key，选择「Web服务」类型
4. 将 Key 配置为环境变量：AMAP_API_KEY=***

配置完成后重新尝试即可！
```

### 配置方式

根据你使用的 Agent，选择对应的配置方式：

| Agent | 配置位置 |
|-------|---------|
| Hermes Agent | `~/.hermes/.env` |
| 其他 Agent | 参考 Agent 文档配置环境变量 |

配置内容：

```bash
AMAP_API_KEY=你的高德Web服务API_Key
```

> 💡 如何申请高德 API Key？见 [docs/API-KEY-GUIDE.md](docs/API-KEY-GUIDE.md)

## 🚀 使用示例

```
用户: 今天吃什么，我在三里屯

Agent: 找到了！北京市朝阳区三里屯
       请问你想吃什么类型？
       🍲火锅 🍱日料 🍔快餐 🔥烧烤 🌶️川菜 🍝西餐 🥘粤菜 🍜面食 🎲随机

用户: 火锅，4个人，有老人

Agent: 明白了！我再确认一下：
       1. 口味偏好？（清淡/重口/辣/不辣）
       2. 距离要求？（步行多久能接受）
       3. 随便吃还是想吃好点的？

用户: 清淡点，近点儿，想吃好点的

Agent: 📍 三里屯附近火锅推荐（共37家，精选3家）

       1. 🏆 海底捞火锅智慧餐厅
          📍 金汇路8-9号中骏世界城E座负一层
          📏 距离: 120米 | ⭐ 评分: 4.5/5.0
          💰 人均: 111元
          推荐理由: 服务细致周到，鸳鸯锅可选，适合老人用餐，环境舒适

       2. 南门四季涮肉
          📍 金汇路8-9号楼
          📏 距离: 150米 | ⭐ 评分: 4.3/5.0
          💰 人均: 98元
          推荐理由: 老北京涮肉，清汤锅底健康，肉质新鲜

       3. 潮汕牛肉火锅
          📍 工体北路甲2号
          📏 距离: 300米 | ⭐ 评分: 4.6/5.0
          💰 人均: 85元
          推荐理由: 清淡鲜美，牛肉现切，性价比高
```

## 📋 功能清单

| 功能 | 状态 |
|------|------|
| 地理编码（地址→坐标） | ✅ |
| POI 周边搜索 | ✅ |
| 交互式需求确认 | ✅ |
| 精选3家推荐 | ✅ |
| 推荐理由撰写 | ✅ |
| 用户偏好记忆 | ✅ |
| 多类型餐厅支持 | ✅ |

## 🔧 支持的餐厅类型

- 🍲 火锅
- 🍱 日料
- 🍔 快餐
- 🔥 烧烤
- 🌶️ 川菜
- 🍝 西餐
- 🥘 粤菜
- 🍜 面食
- 🎲 随机推荐

## 📖 文档

- [安装指南](docs/INSTALL.md)
- [高德 API Key 申请教程](docs/API-KEY-GUIDE.md)
- [使用说明](docs/USAGE.md)

## 🔧 技术细节

- **API**：高德地图 Web 服务 API（地理编码 + POI 搜索）
- **工具依赖**：execute_code（Python 执行能力）
- **配置**：环境变量 `AMAP_API_KEY`

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

如果你在其他 Agent 中成功使用本 Skill，欢迎补充兼容列表。

## 📄 许可证

MIT License - 详见 [LICENSE](LICENSE)

## 🔗 相关链接

- [高德开放平台](https://lbs.amap.com/)
- [地理编码 API 文档](https://lbs.amap.com/api/webservice/guide/api/georegeo)
- [POI搜索 API 文档](https://lbs.amap.com/api/webservice/guide/api/search)