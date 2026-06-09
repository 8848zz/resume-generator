import os
import yaml
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH

def load_config():
    with open("config.yaml", encoding="utf-8") as f:
        return yaml.safe_load(f)

def get_job_content(job_type, config):
    jobs = config["jobs"]
    job_data = jobs.get(job_type, jobs.get("default"))
    return job_data["name"], job_data["skills"], job_data["projects"]

def creat_resume(name, age, phone, email, education, job_type, config):
    """
    生成个人的word简历
    """
    job_name, skills, projects = get_job_content(job_type, config)
    doc = Document()

    # 标题
    title = doc.add_heading("个人简历", level=0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # 基本信息
    doc.add_heading("一、基本信息", level=1)
    doc.add_paragraph(f"姓名：{name}")
    doc.add_paragraph(f"年龄：{age}")
    doc.add_paragraph(f"电话：{phone}")
    doc.add_paragraph(f"邮箱：{email}")
    doc.add_paragraph(f"学历：{education}")
    doc.add_paragraph(f"求职岗位：{job_name}")

    # 专业技能
    doc.add_heading("二、专业技能", level=1)
    for skill in skills:
        doc.add_paragraph(skill, style="List Bullet")

    # 项目经历
    doc.add_heading("三、项目经历", level=1)
    for project in projects:
        doc.add_paragraph(project, style="List Bullet")

    # 自我评价（修正：去掉for循环，正确使用add_paragraph）
    doc.add_heading("四、自我评价", level=1)
    doc.add_paragraph(
        "本人工作认真负责，技术能力熟练，具备良好的学习能力和团队协作能力，"
        "能够快速适应岗位要求，并持续提升专业能力。"
    )

    # 保存文件
    output_dir = config["output"]["directory"]
    os.makedirs(output_dir, exist_ok=True)
    file_name = f"{name}_{job_name}_简历.docx"
    file_path = os.path.join(output_dir, file_name)
    doc.save(file_path)
    print(f"已生成：{file_path}")

def load_candidates():
    with open("candidates.yaml", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    return data.get("candidates", [])


def main():
    config = load_config()
    candidates = load_candidates()

    if not candidates:
        print("candidates.yaml 中没有候选人信息，请先编辑该文件")
        return

    print(f"已读取 {len(candidates)} 位候选人信息，开始生成简历...\n")

    for c in candidates:
        creat_resume(
            name=c["name"],
            age=c["age"],
            phone=c["phone"],
            email=c["email"],
            education=c["education"],
            job_type=c["job_type"],
            config=config,
        )

    print(f"\n全部完成，共生成 {len(candidates)} 份简历")

if __name__ == "__main__":
    main()
