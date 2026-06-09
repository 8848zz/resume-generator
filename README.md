# Resume Generator

从 YAML 配置自动批量生成 Word 简历文档。

## 用法

```bash
pip install pyyaml python-docx
python AI_creat_resume.py
```

## 配置

**`candidates.yaml`** — 候选人信息：

```yaml
candidates:
  - name: "张三"
    age: "28"
    phone: "13800138000"
    email: "zhangsan@example.com"
    education: "本科"
    job_type: python
```

**`config.yaml`** — 岗位模板（技能、项目经历）和输出目录。

## 项目结构

```
.
├── AI_creat_resume.py    # 主程序
├── candidates.yaml       # 候选人数据
├── config.yaml           # 岗位模板配置
└── README.md
```
