# 安装指南

## 前置要求

- 支持 Skill 加载的 AI Agent
- Python 执行能力（execute_code 工具）
- 高德地图 API Key（见下方配置）

## 安装步骤

### 通用方式

将 `SKILL.md` 放入你使用的 Agent 的 Skills 目录：

```
skills/
└── leisure/
    └── what-to-eat-today/
        └── SKILL.md
```

具体路径参考你使用的 Agent 文档。

### Hermes Agent 安装

```bash
cd ~/.hermes/skills/leisure/
git clone https://github.com/yhjrovb29718/what-to-eat-skill.git what-to-eat-today
```

### 手动安装

```bash
# 创建目录（根据你的 Agent 配置调整路径）
mkdir -p skills/leisure/what-to-eat-today

# 复制 SKILL.md
cp SKILL.md skills/leisure/what-to-eat-today/
```

## 配置 API Key

### 方法一：自动配置（首次使用时）

首次使用 Skill 时，会自动检测并引导配置。

### 方法二：环境变量

根据你使用的 Agent 配置环境变量：

```bash
# Linux/Mac
export AMAP_API_KEY=你的高德Web服务API_Key

# 或写入配置文件（参考 Agent 文档）
```

### Hermes Agent 配置

```bash
# 编辑 ~/.hermes/.env
echo "AMAP_API_KEY=你的Key" >> ~/.hermes/.env
```

## 验证安装

重启 Agent，然后：

```
用户: 今天吃什么，我在三里屯
```

如果配置正确，会正常显示餐厅类型选项。
如果未配置，会显示配置引导。

## 卸载

```bash
# 根据你的安装路径调整
rm -rf skills/leisure/what-to-eat-today
```