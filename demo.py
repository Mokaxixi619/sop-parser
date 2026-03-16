#!/usr/bin/env python3
"""
SOP 解析器演示脚本
"""
import json
from sop_parser import SOPParser, match_skills_for_rule, get_all_skills, get_skill


# 示例物业巡查 SOP 文本
SAMPLE_SOP_TEXT = """
物业巡查标准作业程序（SOP）

一、消防安全巡查
1. 消防通道检查：每日9:00-18:00，每2小时巡查一次。检查消防通道是否有杂物堆放、车辆违停。发现异常立即拍照上报，并通知安保队长。
2. 消防器材检查：每日巡查楼层灭火器、消火栓是否完好，压力是否正常。发现缺失或损坏立即填写维保工单。
3. 电梯轿厢检查：每日巡查电梯运行状态，查看是否有异常声响、门关不严等情况。

二、环境卫生巡查
1. 公共区域检查：每日巡查大堂、走廊、楼梯间是否有垃圾堆放、地面污渍。
2. 绿化带巡查：每日检查花草树木生长状况，发现枯萎、虫害及时通知园林公司。

三、安全防范巡查
1. 周界防范：24小时监控周界摄像头，发现人员闯入立即报警。
2. 重点区域：地下停车场、B2层设备房为重点区域，发现非授权人员立即拦截。
3. 夜间巡查：22:00-06:00加强巡查，重点关注出入口、仓库等区域。

四、设备设施巡查
1. 照明检查：每日检查公共区域照明是否正常，发现损坏及时报修。
2. 门禁检查：每日检查门禁系统是否正常运行，发现异常立即通知工程部。
"""


def demo_basic():
    """基础演示：直接解析文本"""
    print("=" * 60)
    print("SOP 解析器演示")
    print("=" * 60)
    
    # 初始化解析器
    parser = SOPParser()
    
    # 解析文本
    print("\n📄 正在解析 SOP 文档...")
    rules = parser.parse_text(SAMPLE_SOP_TEXT)
    
    print(f"\n✅ 解析完成！共提取 {len(rules)} 条规则\n")
    
    # 显示提取的规则
    for rule in rules:
        print(f"【{rule.rule_id}】{rule.name}")
        print(f"   触发时间: {rule.trigger_time}")
        print(f"   检测目标: {rule.detection_target}")
        print(f"   摄像头建议: {rule.camera_suggestion}")
        print(f"   处置剧本: {rule.action_playbook}")
        print(f"   优先级: {rule.priority}")
        
        if rule.matched_skills:
            skill_names = [get_skill(sid).name for sid in rule.matched_skills if get_skill(sid)]
            print(f"   🎯 匹配技能: {', '.join(skill_names)}")
        else:
            print(f"   🎯 匹配技能: 无")
        print()


def demo_skill_matching():
    """技能匹配演示"""
    print("=" * 60)
    print("技能匹配演示")
    print("=" * 60)
    
    # 获取所有技能
    all_skills = get_all_skills()
    print(f"\n📦 技能库共有 {len(all_skills)} 个技能:\n")
    
    for skill in all_skills:
        print(f"  • {skill.name} ({skill.skill_type.value})")
    
    # 测试规则匹配
    test_rules = [
        "发现消防通道有杂物堆放",
        "检测到人员闯入禁行区域",
        "电梯轿厢内有异常",
        "地面有垃圾需要清理",
    ]
    
    print("\n" + "-" * 40)
    print("规则 → 技能匹配测试:")
    print("-" * 40)
    
    for rule_desc in test_rules:
        matched = match_skills_for_rule(rule_desc)
        skill_names = [s.name for s in matched]
        print(f"\n规则: {rule_desc}")
        print(f"匹配: {', '.join(skill_names) if skill_names else '无匹配'}")


def demo_export():
    """导出配置演示"""
    print("\n" + "=" * 60)
    print("导出配置演示")
    print("=" * 60)
    
    parser = SOPParser()
    rules = parser.parse_text(SAMPLE_SOP_TEXT)
    
    # 导出 JSON
    json_path = "output/sop_rules.json"
    parser.export_json(rules, json_path)
    print(f"\n✅ 已导出原始规则: {json_path}")
    
    # 导出系统配置
    config_path = "output/sop_config.json"
    parser.export_rules_config(rules, config_path)
    print(f"✅ 已导出系统配置: {config_path}")
    
    # 读取并显示
    print("\n📋 系统配置预览:")
    print("-" * 40)
    with open(config_path, "r", encoding="utf-8") as f:
        config = json.load(f)
        print(json.dumps(config, ensure_ascii=False, indent=2)[:1500] + "...")


def main():
    """主函数"""
    import os
    
    # 确保输出目录存在
    os.makedirs("output", exist_ok=True)
    
    # 运行演示
    demo_basic()
    demo_skill_matching()
    demo_export()
    
    print("\n" + "=" * 60)
    print("🎉 演示完成!")
    print("=" * 60)


if __name__ == "__main__":
    main()
