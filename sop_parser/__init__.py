"""
SOP Parser Module
物业SOP文档解析器 - 将非结构化文档转换为结构化规则配置
"""

from .core import SOPParser, Rule, DocumentParser, LLMExtractor
from .skills import Skill, SkillType, SkillCategory, SKILL_REGISTRY, get_skill, get_all_skills, search_skills, match_skills_for_rule

__version__ = "1.0.0"

__all__ = [
    "SOPParser",
    "Rule", 
    "DocumentParser",
    "LLMExtractor",
    "Skill",
    "SkillType", 
    "SkillCategory",
    "SKILL_REGISTRY",
    "get_skill",
    "search_skills",
    "match_skills_for_rule"
]
