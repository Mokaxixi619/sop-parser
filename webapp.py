"""
SOP Parser Web 界面
"""
from flask import Flask, render_template_string, request, jsonify
import os
import sys

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sop_parser import SOPParser, get_all_skills, match_skills_for_rule

app = Flask(__name__)

# HTML 模板
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SOP 解析器 - 物业智能巡查规则提取</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; }
        .skill-tag { display: inline-block; padding: 2px 8px; border-radius: 4px; font-size: 12px; margin: 2px; }
        .skill-vision { background: #dbeafe; color: #1e40af; }
        .skill-action { background: #dcfce7; color: #166534; }
        .skill-iot { background: #fef3c7; color: #92400e; }
        .priority-high { color: #dc2626; }
        .priority-medium { color: #f59e0b; }
        .priority-low { color: #22c55e; }
    </style>
</head>
<body class="bg-gray-900 text-gray-100 min-h-screen">
    <div class="container mx-auto px-4 py-8 max-w-6xl">
        <!-- Header -->
        <header class="mb-8">
            <h1 class="text-3xl font-bold text-blue-400">🔍 SOP 解析器</h1>
            <p class="text-gray-400 mt-2">物业智能巡查规则提取工具 - 将 SOP 文档转换为可执行的 AI 巡查配置</p>
        </header>

        <!-- 技能库展示 -->
        <section class="mb-8 bg-gray-800 rounded-lg p-6">
            <h2 class="text-xl font-semibold mb-4">📦 技能库 (共 {{ skills|length }} 个)</h2>
            <div class="flex flex-wrap gap-2">
                {% for skill in skills %}
                <span class="skill-tag skill-{{ skill.skill_type.value }}">
                    {{ skill.name }}
                </span>
                {% endfor %}
            </div>
        </section>

        <!-- 输入区域 -->
        <section class="mb-8 bg-gray-800 rounded-lg p-6">
            <h2 class="text-xl font-semibold mb-4">📄 输入 SOP 文档</h2>
            <textarea id="sopText" 
                class="w-full h-48 bg-gray-700 border border-gray-600 rounded-lg p-4 text-gray-100 focus:border-blue-500 focus:outline-none"
                placeholder="粘贴物业巡查 SOP 文档内容，或直接使用下方示例..."></textarea>
            
            <div class="flex gap-4 mt-4">
                <button onclick="parseSOP()" 
                    class="bg-blue-600 hover:bg-blue-700 text-white px-6 py-2 rounded-lg font-medium transition">
                    �解析 SOP
                </button>
                <button onclick="loadSample()" 
                    class="bg-gray-600 hover:bg-gray-700 text-white px-6 py-2 rounded-lg font-medium transition">
                    📋 加载示例
                </button>
                <button onclick="clearInput()" 
                    class="bg-red-600 hover:bg-red-700 text-white px-6 py-2 rounded-lg font-medium transition">
                    🗑️ 清空
                </button>
            </div>
        </section>

        <!-- 结果展示 -->
        <section id="resultSection" class="hidden">
            <h2 class="text-xl font-semibold mb-4">✅ 解析结果 ({{ rules|length }} 条规则)</h2>
            
            <!-- 统计 -->
            <div class="grid grid-cols-4 gap-4 mb-6">
                <div class="bg-gray-800 rounded-lg p-4 text-center">
                    <div class="text-3xl font-bold text-blue-400">{{ rules|length }}</div>
                    <div class="text-gray-400 text-sm">规则总数</div>
                </div>
                <div class="bg-gray-800 rounded-lg p-4 text-center">
                    <div class="text-3xl font-bold text-green-400">{{ skill_count }}</div>
                    <div class="text-gray-400 text-sm">匹配技能</div>
                </div>
                <div class="bg-gray-800 rounded-lg p-4 text-center">
                    <div class="text-3xl font-bold text-yellow-400">{{ priority_high }}</div>
                    <div class="text-gray-400 text-sm">高优先级</div>
                </div>
                <div class="bg-gray-800 rounded-lg p-4 text-center">
                    <div class="text-3xl font-bold text-purple-400">{{ vision_skills }}</div>
                    <div class="text-gray-400 text-sm">视觉技能</div>
                </div>
            </div>

            <!-- 规则列表 -->
            {% for rule in rules %}
            <div class="bg-gray-800 rounded-lg p-6 mb-4">
                <div class="flex justify-between items-start mb-4">
                    <div>
                        <span class="text-gray-500 text-sm">{{ rule.rule_id }}</span>
                        <h3 class="text-lg font-semibold">{{ rule.name }}</h3>
                    </div>
                    <span class="priority-{{ rule.priority }} font-medium">
                        {% if rule.priority == '高' %}🔴 高{% elif rule.priority == '中' %}🟡 中{% else %}🟢 低{% endif %}
                    </span>
                </div>
                
                <div class="grid grid-cols-2 gap-4 text-sm">
                    <div>
                        <span class="text-gray-500">触发时间:</span>
                        <span class="ml-2">{{ rule.trigger_time or '未指定' }}</span>
                    </div>
                    <div>
                        <span class="text-gray-500">位置:</span>
                        <span class="ml-2">{{ rule.location or '未指定' }}</span>
                    </div>
                    <div class="col-span-2">
                        <span class="text-gray-500">检测目标:</span>
                        <span class="ml-2">{{ rule.detection_target }}</span>
                    </div>
                    <div class="col-span-2">
                        <span class="text-gray-500">处置剧本:</span>
                        <span class="ml-2">{{ rule.action_playbook }}</span>
                    </div>
                </div>

                {% if rule.matched_skills %}
                <div class="mt-4 pt-4 border-t border-gray-700">
                    <span class="text-gray-500 text-sm">🎯 匹配技能:</span>
                    <div class="flex flex-wrap gap-2 mt-2">
                        {% for skill_id in rule.matched_skills %}
                        <span class="skill-tag skill-vision">{{ skill_id }}</span>
                        {% endfor %}
                    </div>
                </div>
                {% endif %}
            </div>
            {% endfor %}

            <!-- 导出 -->
            <div class="mt-6">
                <button onclick="exportConfig()" 
                    class="bg-green-600 hover:bg-green-700 text-white px-6 py-2 rounded-lg font-medium transition">
                    💾 导出配置 (JSON)
                </button>
            </div>
        </section>
    </div>

    <script>
        let currentRules = [];

        function loadSample() {
            document.getElementById('sopText').value = `物业巡查标准作业程序（SOP）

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
2. 门禁检查：每日检查门禁系统是否正常运行，发现异常立即通知工程部。`;
        }

        function clearInput() {
            document.getElementById('sopText').value = '';
            document.getElementById('resultSection').classList.add('hidden');
        }

        async function parseSOP() {
            const text = document.getElementById('sopText').value.trim();
            if (!text) {
                alert('请输入 SOP 文档内容');
                return;
            }

            const btn = event.target;
            btn.disabled = true;
            btn.textContent = '⏳ 解析中...';

            try {
                const response = await fetch('/parse', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({text})
                });
                
                const data = await response.json();
                
                if (data.error) {
                    alert('解析失败: ' + data.error);
                } else {
                    currentRules = data.rules;
                    renderResults(data);
                }
            } catch (e) {
                alert('请求失败: ' + e);
            } finally {
                btn.disabled = false;
                btn.textContent = '�解析 SOP';
            }
        }

        function renderResults(data) {
            const section = document.getElementById('resultSection');
            section.innerHTML = `
                <h2 class="text-xl font-semibold mb-4">✅ 解析结果 (${data.rules.length} 条规则)</h2>
                
                <div class="grid grid-cols-4 gap-4 mb-6">
                    <div class="bg-gray-800 rounded-lg p-4 text-center">
                        <div class="text-3xl font-bold text-blue-400">${data.rules.length}</div>
                        <div class="text-gray-400 text-sm">规则总数</div>
                    </div>
                    <div class="bg-gray-800 rounded-lg p-4 text-center">
                        <div class="text-3xl font-bold text-green-400">${data.skill_count}</div>
                        <div class="text-gray-400 text-sm">匹配技能</div>
                    </div>
                    <div class="bg-gray-800 rounded-lg p-4 text-center">
                        <div class="text-3xl font-bold text-yellow-400">${data.priority_high}</div>
                        <div class="text-gray-400 text-sm">高优先级</div>
                    </div>
                    <div class="bg-gray-800 rounded-lg p-4 text-center">
                        <div class="text-3xl font-bold text-purple-400">${data.vision_skills}</div>
                        <div class="text-gray-400 text-sm">视觉技能</div>
                    </div>
                </div>

                ${data.rules.map((rule, i) => `
                <div class="bg-gray-800 rounded-lg p-6 mb-4">
                    <div class="flex justify-between items-start mb-4">
                        <div>
                            <span class="text-gray-500 text-sm">${rule.rule_id}</span>
                            <h3 class="text-lg font-semibold">${rule.name}</h3>
                        </div>
                        <span class="priority-${rule.priority === '高' ? 'high' : rule.priority === '中' ? 'medium' : 'low'} font-medium">
                            ${rule.priority === '高' ? '🔴 高' : rule.priority === '中' ? '🟡 中' : '🟢 低'}
                        </span>
                    </div>
                    
                    <div class="grid grid-cols-2 gap-4 text-sm">
                        <div><span class="text-gray-500">触发时间:</span><span class="ml-2">${rule.trigger_time || '未指定'}</span></div>
                        <div><span class="text-gray-500">位置:</span><span class="ml-2">${rule.location || '未指定'}</span></div>
                        <div class="col-span-2"><span class="text-gray-500">检测目标:</span><span class="ml-2">${rule.detection_target}</span></div>
                        <div class="col-span-2"><span class="text-gray-500">处置剧本:</span><span class="ml-2">${rule.action_playbook}</span></div>
                    </div>

                    ${rule.matched_skills && rule.matched_skills.length ? `
                    <div class="mt-4 pt-4 border-t border-gray-700">
                        <span class="text-gray-500 text-sm">🎯 匹配技能:</span>
                        <div class="flex flex-wrap gap-2 mt-2">
                            ${rule.matched_skills.map(s => `<span class="skill-tag skill-vision">${s}</span>`).join('')}
                        </div>
                    </div>
                    ` : ''}
                </div>
                `).join('')}

                <div class="mt-6">
                    <button onclick="exportConfig()" class="bg-green-600 hover:bg-green-700 text-white px-6 py-2 rounded-lg font-medium transition">
                        💾 导出配置 (JSON)
                    </button>
                </div>
            `;
            section.classList.remove('hidden');
        }

        function exportConfig() {
            if (!currentRules.length) return;
            
            const blob = new Blob([JSON.stringify(currentRules, null, 2)], {type: 'application/json'});
            const url = URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = 'sop_config.json';
            a.click();
            URL.revokeObjectURL(url);
        }
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    skills = get_all_skills()
    return render_template_string(HTML_TEMPLATE, skills=skills, rules=[], skill_count=0, priority_high=0, vision_skills=0)

@app.route('/parse', methods=['POST'])
def parse():
    data = request.json
    text = data.get('text', '')
    
    parser = SOPParser()
    rules = parser.parse_text(text)
    
    # 统计
    skill_count = sum(len(r.matched_skills) for r in rules)
    priority_high = sum(1 for r in rules if r.priority == '高')
    vision_skills = sum(1 for r in rules for s in r.matched_skills if 'vision' in s)
    
    return jsonify({
        'rules': [
            {
                'rule_id': r.rule_id,
                'name': r.name,
                'trigger_time': r.trigger_time,
                'location': r.location,
                'detection_target': r.detection_target,
                'camera_suggestion': r.camera_suggestion,
                'action_playbook': r.action_playbook,
                'priority': r.priority,
                'matched_skills': r.matched_skills
            }
            for r in rules
        ],
        'skill_count': skill_count,
        'priority_high': priority_high,
        'vision_skills': vision_skills
    })

if __name__ == '__main__':
    print("🚀 启动 SOP 解析器 Web 界面...")
    print("📍 访问地址: http://localhost:5000")
    app.run(host='0.0.0.0', port=5000, debug=True)
