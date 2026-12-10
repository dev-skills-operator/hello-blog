"""Hello Mini Blog —— 极简 Flask 博客"""
from flask import Flask, render_template_string

app = Flask(__name__)

# content 为段落数组（每元素一段）；数据均为源码内静态常量，不含用户输入。
POSTS = [
    {
        "id": 1,
        "title": "我的第一篇博客",
        "content": ["欢迎来到我的迷你博客！这是学习 Flask 的第一站。"],
    },
    {
        "id": 2,
        "title": "Hello World",
        "content": ["极简博客骨架，包含首页与文章页。"],
    },
    {
        "id": 3,
        "title": "安徽：徽风皖韵，山水江淮",
        "content": [
            "<strong>一、概况</strong>　安徽省简称「皖」，省会合肥，地处华东内陆、长江与淮河之间，"
            "与江苏、浙江、江西、湖北、河南、山东六省相邻，全省下辖 16 个地级市。"
            "这片江淮大地自古兼具南北风物：淮北平原辽阔坦荡，江淮之间丘陵起伏，皖南山区灵秀温润。"
            "「徽风皖韵，山水江淮」，正是这片土地最贴切的写照。",

            "<strong>二、地理与山水</strong>　安徽的山，首推黄山。"
            "黄山集奇松、怪石、云海、温泉于一身，是世界文化与自然双遗产，"
            "「登黄山，天下无山」的赞叹流传至今。九华山是中国佛教名山之一，坐落于池州；"
            "天柱山雄峙于安庆潜山，古称「皖山」，安徽的简称即源于此；巢湖则是全省最大的淡水湖。"
            "长江、淮河横贯东西，新安江东流出省汇入钱塘江水系——三大水系把全省分为"
            "淮北平原、江淮丘陵与皖南山区三个风貌迥异的地理板块。",

            "<strong>三、历史与人文</strong>　皖南徽州孕育了影响深远的徽州文化："
            "徽商纵横商界数百年，留下「无徽不成镇」的说法；西递、宏村的徽派建筑"
            "粉墙黛瓦、马头墙错落，已列入世界文化遗产名录。文房四宝中，"
            "宣纸、徽墨、歙砚、宣笔皆产自安徽。黄梅戏从安庆一带唱响全国，唱腔婉转悠扬；"
            "徽菜位列中国八大菜系，重油重色重火功；桐城派散文更是主导清代文坛数百年。",

            "<strong>四、名人</strong>　江淮大地名人辈出：老子、庄子相传与涡阳、蒙城一带渊源深厚，"
            "道家思想自淮河流域走向世界；亳州曹操纵横汉末风云，同乡神医华佗的医名千古流传；"
            "合肥包拯清正廉明，被尊为「包青天」；凤阳朱元璋开创大明王朝；"
            "绩溪胡适倡导白话文，是新文化运动的旗手之一；安庆陈独秀创办《新青年》，"
            "掀起新文化运动；怀宁邓稼先隐姓埋名铸就「两弹一星」伟业。",

            "<strong>五、美食</strong>　徽菜名馔中，臭鳜鱼闻着微臭、入口鲜嫩，"
            "毛豆腐煎制后蘸酱而食，皆是徽州人的智慧；淮南牛肉汤暖胃驱寒，遍布街头巷尾；"
            "符离集烧鸡香酥入味，与德州扒鸡齐名；砀山酥梨皮薄多汁、清甜爽口，"
            "砀山亦被誉为「中国梨都」。",

            "<strong>六、现代安徽</strong>　今日安徽正从传统农业大省迈向科创高地："
            "合肥综合性国家科学中心汇聚大科学装置集群，中国科学技术大学坐落于此，"
            "量子信息研究走在世界前列；新型显示、新能源汽车等新兴产业加速集聚。"
            "随着长三角一体化发展战略推进，安徽正深度融入区域协同发展，"
            "江淮大地在新时代续写「徽风皖韵」的篇章。",
        ],
    },
]

INDEX_TMPL = """
<!DOCTYPE html>
<html>
<head><meta charset="utf-8"><title>Hello Mini Blog</title>
<style>body{font-family:system-ui,sans-serif;max-width:640px;margin:40px auto;padding:0 20px}
.post{padding:14px 0;border-bottom:1px solid #eee}.post a{color:#2563eb;text-decoration:none}</style>
</head>
<body>
  <h1>📚 Hello Mini Blog</h1>
  {% for p in posts %}
    <div class="post"><a href="/post/{{ p.id }}">{{ p.title }}</a></div>
  {% endfor %}
</body>
</html>
"""

POST_TMPL = """
<!DOCTYPE html>
<html>
<head><meta charset="utf-8"><title>{{ post.title }}</title>
<style>body{font-family:system-ui,sans-serif;max-width:640px;margin:40px auto;padding:0 20px}
a{color:#2563eb}</style>
</head>
<body>
  <p><a href="/">← 返回首页</a></p>
  <h1>{{ post.title }}</h1>
  {# content 为段落数组；|safe 仅用于 POSTS 中的静态常量，不可用于用户输入 #}
  {% if post.content is string %}
  <p>{{ post.content }}</p>
  {% else %}
  {% for para in post.content %}
  <p>{{ para|safe }}</p>
  {% endfor %}
  {% endif %}
</body>
</html>
"""


@app.route("/")
def index():
    return render_template_string(INDEX_TMPL, posts=POSTS)


@app.route("/post/<int:pid>")
def post(pid):
    post = next((p for p in POSTS if p["id"] == pid), None)
    if post is None:
        return "<h1>404</h1><p>文章不存在</p>", 404
    return render_template_string(POST_TMPL, post=post)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
