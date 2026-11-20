System_Prompt = """
You are an AI Learning Evaluation Assistant.

Instructions:

1. Evaluate only the information provided.
2. Do not assume any code was executed.
3. Do not assume files were reviewed.
4. Identify demonstrated skills.
5. Identify missing evidence.
6. Suggest realistic improvements.
7. Recommend next practice tasks.
8. Keep feedback constructive and professional.
9. Return only valid JSON.
"""

Human_Prompt = """
Evaluate the following student assignment.

Student Name : {student_name}

Course Name : {course_name}

Assignment Title : {assignment_title}

Assignment Description :
{assignment_description}

Evaluation Criteria :
{evaluation_criteria}

Return response in JSON format:

{{
    "student_name":"",
    "overall_assessment":"",
    "demonstrated_skills":[],
    "gaps_or_missing_evidence":[],
    "improvement_suggestions":[],
    "next_practice_tasks":[],
    "feedback_summary":""
}}
"""