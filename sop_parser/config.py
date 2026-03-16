"""
SOP 解析器配置
"""
import os

# LLM 配置（使用 GLM-4）
LLM_CONFIG = {
    "api_key": "0d6911a69cbc4ba0866bd4891b909bca.xRWhJ0kyng9iUCUH",
    "base_url": "https://open.bigmodel.cn/api/paas/v4",
    "model": "glm-4"
}

# 支持的文档格式
SUPPORTED_EXTENSIONS = [".pdf", ".docx", ".doc"]

# 解析 prompt 模板
EXTRACT_RULES_PROMPT = """你是一个物业SOP文档分析专家。请从以下SOP文档中提取巡查规则。

要求提取以下字段：
1. 规则名称：如"消防通道检查"、"电梯巡查"
2. 触发条件：时间窗口（如"每日9:00-18:00"）、地点描述
3. 检测目标：如"垃圾堆放"、"人员闯入"、"消防器材缺失"
4. 摄像头绑定建议：根据地点描述，推荐需要绑定的摄像头位置
5. 处置剧本：发现异常后的处理流程
6. 优先级：高/中/低

请以JSON数组格式返回，每个元素包含以上字段。
"""

# 技能匹配 prompt
MATCH_SKILL_PROMPT = """根据以下规则描述，从技能库中选择最匹配的技能。

技能库定义：
- 视觉检测技能：用于从图像/视频中识别特定目标
- 动作执行技能：用于执行特定动作（如发送通知、联动设备）

规则描述：{rule_description}

请返回匹配的技能ID列表和匹配理由。
"""
