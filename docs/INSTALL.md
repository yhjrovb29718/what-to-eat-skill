# 安装指南

## 前置要求

- Hermes Agent 已安装
- Python 环境（Hermes 依赖）
- 高德地图 API Key（见下方配置）

## 安装步骤

### 方式一：克隆到 Skills 目录（推荐）

```bash
# 进入 Hermes Skills 目录
cd ~/.hermes/skills/leisure/

# 克隆项目
git clone https://github.com/yhjrovb29718/what-to-eat-skill.git what-to-eat-today
```

### 方式二：手动安装

```bash
# 创建目录
mkdir -p ~/.hermes/skills/leisure/what-to-eat-today

# 复制 SKILL.md
cp SKILL.md ~/.hermes/skills/leisure/what-to-eat-today/
```

## 配置 API Key

### 方法一：自动配置（首次使用时）

首次使用 Skill 时，会自动检测并引导配置。

### 方法二：手动配置

在 `~/.hermes/.env` 文件中添加：

```bash
AMAP_API_KEY=你的高德Web服务API_Key
```

### 方法三：复制示例配置

```bash
cp .env.example ~/.hermes/.env.example
# 然后编辑 ~/.hermes/.env 填入你的 Key
```

## 验证安装

重启 Hermes Agent，然后：

```
用户: 今天吃什么，我在三里屯
```

如果配置正确，会正常显示餐厅类型选项。
如果未配置，会显示配置引导。

## 卸载

```bash
rm -rf ~/.hermes/skills/leisure/what-to-eat-today
```