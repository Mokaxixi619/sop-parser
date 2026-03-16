"""
SOP 解析器核心模块
"""
import json
import re
from dataclasses import dataclass, asdict
from typing import List, Optional
from pathlib import Path

# 文档解析库
try:
    import fitz  # PyMuPDF
except ImportError:
    fitz = None

try:
    from docx import Document
except ImportError:
    Document = None

from .config import LLM_CONFIG, EXTRACT_RULES_PROMPT, MATCH_SKILL_PROMPT
from .skills import Skill, match_skills_for_rule, get_skill


@dataclass
class Rule:
    """解析出的规则"""
    rule_id: str
    name: str
    trigger_time: str          # 触发时间
    location: str              # 地点
    detection_target: str      # 检测目标
    camera_suggestion: str      # 摄像头建议
    action_playbook: str       # 处置剧本
    priority: str              # 优先级
    matched_skills: List[str]  # 匹配的技能ID列表


class DocumentParser:
    """文档解析器"""
    
    @staticmethod
    def parse_pdf(file_path: str) -> str:
        """解析 PDF 文件"""
        if fitz is None:
            raise ImportError("请安装 pymupdf: pip install pymupdf")
        
        doc = fitz.open(file_path)
        text = ""
        for page in doc:
            text += page.get_text()
        return text
    
    @staticmethod
    def parse_docx(file_path: str) -> str:
        """解析 Word 文件"""
        if Document is None:
            raise ImportError("请安装 python-docx: pip install python-docx")
        
        doc = Document(file_path)
        text = ""
        for para in doc.paragraphs:
            text += para.text + "\n"
        return text
    
    @staticmethod
    def parse(file_path: str) -> str:
        """通用解析入口"""
        path = Path(file_path)
        suffix = path.suffix.lower()
        
        if suffix == ".pdf":
            return DocumentParser.parse_pdf(file_path)
        elif suffix in [".docx", ".doc"]:
            return DocumentParser.parse_docx(file_path)
        else:
            raise ValueError(f"不支持的文件格式: {suffix}")


class LLMExtractor:
    """LLM 规则提取器"""
    
    def __init__(self, config: dict = None):
        self.config = config or LLM_CONFIG
        self.api_key = self.config.get("api_key")
        self.base_url = self.config.get("base_url", "https://open.bigmodel.cn/api/paas/v4")
        self.model = self.config.get("model", "glm-4")
    
    def _call_api(self, prompt: str, content: str) -> str:
        """调用 GLM API"""
        import requests
        
        url = f"{self.base_url}/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        data = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": prompt},
                {"role": "user", "content": content}
            ],
            "temperature": 0.7
        }
        
        response = requests.post(url, headers=headers, json=data, timeout=60)
        response.raise_for_status()
        
        result = response.json()
        return result["choices"][0]["message"]["content"]
    
    def extract_rules(self, document_text: str) -> List[Rule]:
        """从文档文本中提取规则"""
        # 调用 LLM 提取
        try:
            raw_response = self._call_api(EXTRACT_RULES_PROMPT, document_text)
        except Exception as e:
            print(f"LLM 调用失败: {e}")
            # 如果 LLM 调用失败，使用简单规则提取
            return self._fallback_extract(document_text)
        
        # 解析 JSON 响应
        try:
            # 尝试提取 JSON 部分
            json_match = re.search(r'\[.*\]', raw_response, re.DOTALL)
            if json_match:
                rules_data = json.loads(json_match.group())
            else:
                rules_data = json.loads(raw_response)
        except json.JSONDecodeError:
            print(f"JSON 解析失败，使用简单提取: {raw_response}")
            return self._fallback_extract(document_text)
        
        # 转换为 Rule 对象
        rules = []
        for i, rule_data in enumerate(rules_data):
            rule = Rule(
                rule_id=f"rule_{i+1:03d}",
                name=rule_data.get("规则名称", "未命名规则"),
                trigger_time=rule_data.get("触发条件", ""),
                location=rule_data.get("地点", ""),
                detection_target=rule_data.get("检测目标", ""),
                camera_suggestion=rule_data.get("摄像头绑定建议", ""),
                action_playbook=rule_data.get("处置剧本", ""),
                priority=rule_data.get("优先级", "中"),
                matched_skills=[]
            )
            
            # 自动匹配技能
            detection_text = f"{rule.name} {rule.detection_target}"
            matched = match_skills_for_rule(detection_text)
            rule.matched_skills = [s.skill_id for s in matched]
            
            rules.append(rule)
        
        return rules
    
    def _fallback_extract(self, text: str) -> List[Rule]:
        """简单的规则提取（当 LLM 不可用时）"""
        rules = []
        
        # 简单的关键词检测
        patterns = {
            "消防": ["消防通道", "消防器材", "灭火器"],
            "电梯": ["电梯", "轿厢"],
            "垃圾": ["垃圾", "杂物", "堆放"],
            "人员": ["人员", "闯入", "进入"],
            "车辆": ["车辆", "违停", "闯入"],
            "烟火": ["火", "烟", "火灾"],
        }
        
        lines = text.split("\n")
        rule_id = 1
        
        for line in lines:
            # 跳过太短的行
            if len(line) < 10:
                continue
            
            # 检测是否包含规则关键词
            detected_category = None
            for category, keywords in patterns.items():
                if any(kw in line for kw in keywords):
                    detected_category = category
                    break
            
            if detected_category:
                # 创建规则
                rule = Rule(
                    rule_id=f"rule_{rule_id:03d}",
                    name=f"{detected_category}巡查规则",
                    trigger_time="每日定时",
                    location="自动识别",
                    detection_target=line.strip(),
                    camera_suggestion="根据位置自动绑定",
                    action_playbook="发现异常自动派单",
                    priority="中",
                    matched_skills=[]
                )
                
                # 匹配技能
                matched = match_skills_for_rule(line)
                rule.matched_skills = [s.skill_id for s in matched]
                
                rules.append(rule)
                rule_id += 1
        
        return rules


class SOPParser:
    """SOP 解析器主类"""
    
    def __init__(self, llm_config: dict = None):
        self.parser = DocumentParser()
        self.extractor = LLMExtractor(llm_config)
    
    def parse(self, file_path: str) -> List[Rule]:
        """解析 SOP 文件"""
        # 1. 解析文档
        text = self.parser.parse(file_path)
        
        # 2. 提取规则
        rules = self.extractor.extract_rules(text)
        
        return rules
    
    def parse_text(self, text: str) -> List[Rule]:
        """直接解析文本"""
        rules = self.extractor.extract_rules(text)
        return rules
    
    def export_json(self, rules: List[Rule], output_path: str):
        """导出为 JSON"""
        data = {
            "total_rules": len(rules),
            "rules": [asdict(rule) for rule in rules]
        }
        
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        
        return output_path
    
    def export_rules_config(self, rules: List[Rule], output_path: str):
        """
        导出为系统可导入的配置格式
        """
        config = {
            "sop_config": {
                "version": "1.0",
                "total_rules": len(rules),
                "generated_at": "2026-03-16"
            },
            "rules": []
        }
        
        for rule in rules:
            # 获取完整技能信息
            skills = []
            for skill_id in rule.matched_skills:
                skill = get_skill(skill_id)
                if skill:
                    skills.append({
                        "skill_id": skill.skill_id,
                        "name": skill.name,
                        "type": skill.skill_type.value,
                        "model": skill.model_name,
                        "threshold": skill.confidence_threshold
                    })
            
            rule_config = {
                "rule_id": rule.rule_id,
                "name": rule.name,
                "trigger": {
                    "time_window": rule.trigger_time,
                    "location": rule.location
                },
                "detection": {
                    "target": rule.detection_target,
                    "camera_suggestion": rule.camera_suggestion
                },
                "action": {
                    "playbook": rule.action_playbook,
                    "priority": rule.priority
                },
                "skills": skills
            }
            config["rules"].append(rule_config)
        
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(config, f, ensure_ascii=False, indent=2)
        
        return output_path
