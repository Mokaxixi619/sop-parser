"""
技能定义模块
包含虚构的示例技能，用于验证 SOP 解析流程
"""
from dataclasses import dataclass
from typing import List, Optional
from enum import Enum


class SkillType(Enum):
    """技能类型"""
    VISION_DETECTION = "vision_detection"  # 视觉检测
    ACTION_EXECUTE = "action_execute"       # 动作执行
    IOT_LINKAGE = "iot_linkage"             # 物联联动


class SkillCategory(Enum):
    """技能分类"""
    SAFETY = "safety"           # 安防类
    ENVIRONMENT = "environment" # 环境类
    FIRE = "fire"              # 消防类
    EQUIPMENT = "equipment"    # 设备类


@dataclass
class Skill:
    """技能定义"""
    skill_id: str
    name: str
    description: str
    skill_type: SkillType
    category: SkillCategory
    # 视觉检测专用
    model_name: Optional[str] = None
    confidence_threshold: float = 0.8
    # 动作执行专用
    action_command: Optional[str] = None
    # 物联联动专用
    iot_device: Optional[str] = None
    iot_action: Optional[str] = None


# 虚构的示例技能库
SKILL_REGISTRY = {
    # 安防类
    "person_intrusion": Skill(
        skill_id="person_intrusion",
        name="人员闯入检测",
        description="检测指定区域内是否有非授权人员进入",
        skill_type=SkillType.VISION_DETECTION,
        category=SkillCategory.SAFETY,
        model_name="yolo-person-v8",
        confidence_threshold=0.85
    ),
    "vehicle_intrusion": Skill(
        skill_id="vehicle_intrusion",
        name="车辆闯入检测",
        description="检测禁止车辆进入的区域是否有车辆进入",
        skill_type=SkillType.VISION_DETECTION,
        category=SkillCategory.SAFETY,
        model_name="yolo-vehicle-v8",
        confidence_threshold=0.80
    ),
    "face_recognition": Skill(
        skill_id="face_recognition",
        name="人脸识别",
        description="识别画面中的人员身份",
        skill_type=SkillType.VISION_DETECTION,
        category=SkillCategory.SAFETY,
        model_name="faceNet-v3",
        confidence_threshold=0.90
    ),
    "gather_detection": Skill(
        skill_id="gather_detection",
        name="人群聚集检测",
        description="检测是否有异常人群聚集",
        skill_type=SkillType.VISION_DETECTION,
        category=SkillCategory.SAFETY,
        model_name="yolo-crowd-v8",
        confidence_threshold=0.75
    ),
    
    # 环境类
    "garbage_detection": Skill(
        skill_id="garbage_detection",
        name="垃圾堆放检测",
        description="检测地面是否有垃圾堆放",
        skill_type=SkillType.VISION_DETECTION,
        category=SkillCategory.ENVIRONMENT,
        model_name="yolo-garbage-v8",
        confidence_threshold=0.80
    ),
    "water_leakage": Skill(
        skill_id="water_leakage",
        name="漏水检测",
        description="检测是否有水管漏水/积水",
        skill_type=SkillType.VISION_DETECTION,
        category=SkillCategory.ENVIRONMENT,
        model_name="yolo-water-v8",
        confidence_threshold=0.75
    ),
    "flower_wilt": Skill(
        skill_id="flower_wilt",
        name="花草枯萎检测",
        description="检测绿化区域花草是否枯萎",
        skill_type=SkillType.VISION_DETECTION,
        category=SkillCategory.ENVIRONMENT,
        model_name="yolo-plant-v8",
        confidence_threshold=0.70
    ),
    
    # 消防类
    "fire_detection": Skill(
        skill_id="fire_detection",
        name="烟火检测",
        description="检测是否有火焰或烟雾",
        skill_type=SkillType.VISION_DETECTION,
        category=SkillCategory.FIRE,
        model_name="yolo-fire-v8",
        confidence_threshold=0.90
    ),
    "fire_extinguisher_missing": Skill(
        skill_id="fire_extinguisher_missing",
        name="消防器材缺失检测",
        description="检测消防器材箱是否缺失器材",
        skill_type=SkillType.VISION_DETECTION,
        category=SkillCategory.FIRE,
        model_name="yolo-equipment-v8",
        confidence_threshold=0.85
    ),
    "fire_channel_block": Skill(
        skill_id="fire_channel_block",
        name="消防通道占用检测",
        description="检测消防通道是否被占用",
        skill_type=SkillType.VISION_DETECTION,
        category=SkillCategory.FIRE,
        model_name="yolo-obstacle-v8",
        confidence_threshold=0.80
    ),
    
    # 设备类
    "elevator_status": Skill(
        skill_id="elevator_status",
        name="电梯状态监测",
        description="监测电梯是否正常运行",
        skill_type=SkillType.VISION_DETECTION,
        category=SkillCategory.EQUIPMENT,
        model_name="yolo-elevator-v8",
        confidence_threshold=0.85
    ),
    "light_status": Skill(
        skill_id="light_status",
        name="照明状态检测",
        description="检测照明设备是否正常开启",
        skill_type=SkillType.VISION_DETECTION,
        category=SkillCategory.EQUIPMENT,
        model_name="yolo-light-v8",
        confidence_threshold=0.80
    ),
    "door_status": Skill(
        skill_id="door_status",
        name="门禁状态检测",
        description="检测门是否异常敞开或损坏",
        skill_type=SkillType.VISION_DETECTION,
        category=SkillCategory.EQUIPMENT,
        model_name="yolo-door-v8",
        confidence_threshold=0.80
    ),
    "escalator_status": Skill(
        skill_id="escalator_status",
        name="扶梯状态监测",
        description="监测扶梯是否正常运行，有无异常",
        skill_type=SkillType.VISION_DETECTION,
        category=SkillCategory.EQUIPMENT,
        model_name="yolo-escalator-v8",
        confidence_threshold=0.85
    ),
    
    # 安防类 - 更多
    "stranger_detection": Skill(
        skill_id="stranger_detection",
        name="陌生人识别",
        description="识别画面中是否有陌生人出现",
        skill_type=SkillType.VISION_DETECTION,
        category=SkillCategory.SAFETY,
        model_name="yolo-stranger-v8",
        confidence_threshold=0.80
    ),
    "fighting_detection": Skill(
        skill_id="fighting_detection",
        name="打架斗殴检测",
        description="检测是否有人员打架斗殴",
        skill_type=SkillType.VISION_DETECTION,
        category=SkillCategory.SAFETY,
        model_name="action-fight-v8",
        confidence_threshold=0.90
    ),
    "trespassing_detection": Skill(
        skill_id="trespassing_detection",
        name="周界翻越检测",
        description="检测是否有人员翻越围栏/围墙",
        skill_type=SkillType.VISION_DETECTION,
        category=SkillCategory.SAFETY,
        model_name="yolo-fence-v8",
        confidence_threshold=0.85
    ),
    "valuable_protection": Skill(
        skill_id="valuable_protection",
        name="贵重物品看护",
        description="检测贵重物品是否被移动或拿走",
        skill_type=SkillType.VISION_DETECTION,
        category=SkillCategory.SAFETY,
        model_name="yolo-valuable-v8",
        confidence_threshold=0.85
    ),
    
    # 环境类 - 更多
    "puddle_detection": Skill(
        skill_id="puddle_detection",
        name="积水检测",
        description="检测地面是否有异常积水",
        skill_type=SkillType.VISION_DETECTION,
        category=SkillCategory.ENVIRONMENT,
        model_name="yolo-puddle-v8",
        confidence_threshold=0.75
    ),
    "graffiti_detection": Skill(
        skill_id="graffiti_detection",
        name="涂鸦检测",
        description="检测墙面是否有涂鸦",
        skill_type=SkillType.VISION_DETECTION,
        category=SkillCategory.ENVIRONMENT,
        model_name="yolo-graffiti-v8",
        confidence_threshold=0.70
    ),
    "sign_damage": Skill(
        skill_id="sign_damage",
        name="标识牌损坏检测",
        description="检测标识牌是否损坏或缺失",
        skill_type=SkillType.VISION_DETECTION,
        category=SkillCategory.ENVIRONMENT,
        model_name="yolo-sign-v8",
        confidence_threshold=0.75
    ),
    "furniture_damage": Skill(
        skill_id="furniture_damage",
        name="公共设施损坏检测",
        description="检测座椅、垃圾桶等公共设施是否损坏",
        skill_type=SkillType.VISION_DETECTION,
        category=SkillCategory.ENVIRONMENT,
        model_name="yolo-furniture-v8",
        confidence_threshold=0.75
    ),
    "parking_illegal": Skill(
        skill_id="parking_illegal",
        name="违停检测",
        description="检测是否有车辆违规停放",
        skill_type=SkillType.VISION_DETECTION,
        category=SkillCategory.ENVIRONMENT,
        model_name="yolo-parking-v8",
        confidence_threshold=0.80
    ),
    "parking_count": Skill(
        skill_id="parking_count",
        name="车位占用统计",
        description="统计停车场车位占用情况",
        skill_type=SkillType.VISION_DETECTION,
        category=SkillCategory.ENVIRONMENT,
        model_name="yolo-parking-count-v8",
        confidence_threshold=0.85
    ),
    
    # 消防类 - 更多
    "smoke_detection": Skill(
        skill_id="smoke_detection",
        name="烟雾检测",
        description="检测是否有烟雾出现",
        skill_type=SkillType.VISION_DETECTION,
        category=SkillCategory.FIRE,
        model_name="yolo-smoke-v8",
        confidence_threshold=0.85
    ),
    "fire_extinguisher_status": Skill(
        skill_id="fire_extinguisher_status",
        name="灭火器状态检测",
        description="检测灭火器是否在位、压力是否正常",
        skill_type=SkillType.VISION_DETECTION,
        category=SkillCategory.FIRE,
        model_name="yolo-extinguisher-v8",
        confidence_threshold=0.80
    ),
    "hydrant_status": Skill(
        skill_id="hydrant_status",
        name="消火栓状态检测",
        description="检测消火栓是否完好",
        skill_type=SkillType.VISION_DETECTION,
        category=SkillCategory.FIRE,
        model_name="yolo-hydrant-v8",
        confidence_threshold=0.80
    ),
    "exit_block": Skill(
        skill_id="exit_block",
        name="安全出口堵塞检测",
        description="检测安全出口是否被堵塞",
        skill_type=SkillType.VISION_DETECTION,
        category=SkillCategory.FIRE,
        model_name="yolo-exit-v8",
        confidence_threshold=0.80
    ),
    
    # 动作执行类
    "send_alert": Skill(
        skill_id="send_alert",
        name="发送告警通知",
        description="通过钉钉/短信发送告警通知",
        skill_type=SkillType.ACTION_EXECUTE,
        category=SkillCategory.SAFETY,
        action_command="notify.send"
    ),
    "create_workorder": Skill(
        skill_id="create_workorder",
        name="创建工单",
        description="自动创建异常处置工单",
        skill_type=SkillType.ACTION_EXECUTE,
        category=SkillCategory.SAFETY,
        action_command="workorder.create"
    ),
    "play_audio": Skill(
        skill_id="play_audio",
        name="播放语音",
        description="通过扬声器播放语音提醒",
        skill_type=SkillType.IOT_LINKAGE,
        category=SkillCategory.SAFETY,
        iot_device="speaker",
        iot_action="play"
    ),
    "lock_door": Skill(
        skill_id="lock_door",
        name="远程锁门",
        description="远程锁定指定门禁",
        skill_type=SkillType.IOT_LINKAGE,
        category=SkillCategory.SAFETY,
        iot_device="door_access",
        iot_action="lock"
    ),
    "unlock_emergency": Skill(
        skill_id="unlock_emergency",
        name="紧急开门",
        description="紧急情况下远程开门",
        skill_type=SkillType.IOT_LINKAGE,
        category=SkillCategory.SAFETY,
        iot_device="door_access",
        iot_action="unlock"
    ),
    "light_on": Skill(
        skill_id="light_on",
        name="远程开灯",
        description="远程开启指定区域照明",
        skill_type=SkillType.IOT_LINKAGE,
        category=SkillCategory.EQUIPMENT,
        iot_device="light",
        iot_action="on"
    ),
    "call_police": Skill(
        skill_id="call_police",
        name="一键报警",
        description="自动拨打110报警",
        skill_type=SkillType.ACTION_EXECUTE,
        category=SkillCategory.SAFETY,
        action_command="emergency.call.police"
    ),
}


def get_skill(skill_id: str) -> Optional[Skill]:
    """获取技能定义"""
    return SKILL_REGISTRY.get(skill_id)


def get_all_skills() -> List[Skill]:
    """获取所有技能"""
    return list(SKILL_REGISTRY.values())


def search_skills(keywords: List[str]) -> List[Skill]:
    """根据关键词搜索技能"""
    results = []
    for skill in SKILL_REGISTRY.values():
        # 检查名称和描述是否包含关键词
        text = f"{skill.name} {skill.description}".lower()
        if any(kw.lower() in text for kw in keywords):
            results.append(skill)
    return results


def match_skills_for_rule(rule_description: str) -> List[Skill]:
    """
    根据规则描述匹配最合适的技能
    这里使用简单的关键词匹配，后续可以接入 LLM 做智能匹配
    """
    description = rule_description.lower()
    matched_skills = []
    
    # 关键词到技能的映射
    keyword_map = {
        # 消防类
        "人员": ["person_intrusion", "face_recognition", "stranger_detection"],
        "闯入": ["person_intrusion", "vehicle_intrusion", "trespassing_detection"],
        "翻越": ["trespassing_detection"],
        "周界": ["trespassing_detection"],
        "车": ["vehicle_intrusion", "parking_illegal", "parking_count"],
        "违停": ["parking_illegal", "vehicle_intrusion"],
        "停放": ["parking_illegal", "parking_count"],
        "垃圾": ["garbage_detection"],
        "杂物": ["garbage_detection"],
        "堆放": ["garbage_detection", "fire_channel_block"],
        "火": ["fire_detection"],
        "烟雾": ["smoke_detection", "fire_detection"],
        "消防": ["fire_extinguisher_missing", "fire_channel_block", "fire_extinguisher_status", "hydrant_status", "exit_block"],
        "灭火器": ["fire_extinguisher_missing", "fire_extinguisher_status"],
        "消火栓": ["hydrant_status"],
        "通道": ["fire_channel_block", "exit_block"],
        "出口": ["exit_block"],
        
        # 电梯设备
        "电梯": ["elevator_status"],
        "扶梯": ["escalator_status"],
        "门禁": ["door_status", "lock_door", "unlock_emergency"],
        "门": ["door_status", "lock_door", "unlock_emergency"],
        
        # 照明
        "照明": ["light_status", "light_on"],
        "灯": ["light_status", "light_on"],
        
        # 环境类
        "聚集": ["gather_detection"],
        "人群": ["gather_detection"],
        "漏水": ["water_leakage", "puddle_detection"],
        "积水": ["puddle_detection"],
        "花草": ["flower_wilt"],
        "植物": ["flower_wilt"],
        "绿化": ["flower_wilt"],
        "枯萎": ["flower_wilt"],
        "涂鸦": ["graffiti_detection"],
        "损坏": ["furniture_damage", "sign_damage"],
        "标识牌": ["sign_damage"],
        "设施": ["furniture_damage"],
        
        # 安防
        "陌生人": ["stranger_detection"],
        "打架": ["fighting_detection"],
        "斗殴": ["fighting_detection"],
        "贵重": ["valuable_protection"],
        "偷盗": ["person_intrusion", "valuable_protection"],
        
        # 动作
        "报警": ["send_alert", "call_police"],
        "通知": ["send_alert"],
        "工单": ["create_workorder"],
        "派单": ["create_workorder"],
        "语音": ["play_audio"],
        "喊话": ["play_audio"],
        "锁门": ["lock_door"],
        "开门": ["unlock_emergency"],
    }
    
    for keyword, skill_ids in keyword_map.items():
        if keyword in description:
            for skill_id in skill_ids:
                skill = SKILL_REGISTRY.get(skill_id)
                if skill and skill not in matched_skills:
                    matched_skills.append(skill)
    
    return matched_skills
