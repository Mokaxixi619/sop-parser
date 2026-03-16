# SOP Parser - 物业智能巡查规则提取工具

将物业 SOP 文档转换为可执行的 AI 巡查配置。

## 功能

- 📄 **SOP 解析** - 从 PDF/Word 文档提取巡查规则
- 🤖 **智能技能匹配** - 根据规则自动推荐可用 AI 技能
- 📦 **技能库** - 35+ 虚构技能（验证流程用）
- 💾 **配置导出** - 生成可导入系统的 JSON 配置

## 快速开始

```bash
# 克隆项目
git clone https://github.com/mokaxixi619/sop-parser.git
cd sop-parser

# 创建虚拟环境
python3 -m venv venv
source venv/bin/activate

# 安装依赖
pip install flask pymupdf python-docx

# 启动 Web 界面
python webapp.py
```

访问 http://localhost:5500

## 项目结构

```
sop-parser/
├── sop_parser/
│   ├── __init__.py
│   ├── config.py       # 配置
│   ├── core.py         # 核心解析引擎
│   └── skills.py       # 技能库定义
├── webapp.py           # Web 界面
├── demo.py             # CLI 演示
└── README.md
```

## 技能库

| 分类 | 技能 |
|-----|-----|
| 安防 | 人员闯入、车辆闯入、人脸识别、人群聚集、陌生人识别、打架斗殴、周界翻越 |
| 环境 | 垃圾检测、积水检测、花草枯萎、涂鸦检测、违停检测 |
| 消防 | 烟火检测、烟雾检测、消防通道占用、灭火器状态 |
| 设备 | 电梯状态、照明检测、门禁状态、扶梯监测 |
| 动作 | 发送告警、创建工单、播放语音、远程锁门 |

## 演示

![SOP Parser Demo](screenshot.png)

## License

MIT
