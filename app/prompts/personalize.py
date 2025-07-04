import time

def __build_prompt__(goal, student):
    # Unpack student info
    name, age, country, interests, performance, preferred_time, religious_awareness, learning_style = student
    
    # Unpack goal info
    content_type = goal.get('content_type', 'story')
    content_name = goal.get('content_name')  # Renamed for clarity
    
    # Get current time and handle time matching logic
    now = time.strftime("%H:%M", time.localtime())
    is_preferred_time = now == preferred_time

    print(now)
    
    # Handle content type matching with learning style
    content_style_match = _check_content_style_match(content_type, learning_style)

    # Handle interests as a comma-separated string
    interests = ', '.join(interests) if isinstance(interests, list) else interests
    
    # Build the core prompt
    prompt = f"""أنت نموذج لغوي ذكي. مهمتك هي إنشاء إشعار مخصص لطلبة منصة تعليم إلكتروني باللغة العربية، بناءً على معلومات الطالب والهدف من الإشعار التالية:

- اسم الطالب: {name}
- عمر الطالب: {age}
- الدولة: {country}
- الاهتمامات أو الموضوعات المفضلة: {interests}
- مستوى الأداء الحالي: {performance}
- الوقت المفضل للدراسة: {preferred_time}
- الوعي الديني (منخفض/متوسط/مرتفع): {religious_awareness}
- أسلوب التعلم المفضل: {learning_style}
- نوع المحتوى: {content_type}
- اسم أو وصف المحتوى: {content_name}

**معلومات إضافية للسياق:**
- الوقت الحالي: {now}
- هل الوقت الحالي يطابق الوقت المفضل؟ {'نعم' if is_preferred_time else 'لا'}
- هل نوع المحتوى يطابق أسلوب التعلم المفضل؟ {'نعم' if content_style_match else 'لا'}

**تعليمات إنشاء الإشعار:**
1. استخدم اللغة العربية فقط، بصيغة ودودة ومحفّزة.
2. ابدأ الإشعار بذكر اسم الطالب بطريقة شخصية (مثلاً "أهلاً {name}!").
3. اذكر اسم المحتوى ({content_name}) بوضوح في الإشعار.
4. إذا كان نوع المحتوى يطابق أسلوب التعلم المفضل، أشر إلى ذلك إيجابياً.
5. {"أضف 2-3 رموز تعبيرية مناسبة ضمن النص" if age < 13 else "استخدم رمز تعبيري واحد فقط في نهاية الإشعار"}.
6. {"اذكر أن هذا هو الوقت المثالي للبدء الآن" if is_preferred_time else "لا تذكر الوقت الحالي"}.
7. {"استخدم تعابير تحترم الحساسية الدينية" if religious_awareness == 'مرتفع' else "استخدم أسلوباً ودياً عادياً"}.
8. اجعل النص قصير (1-3 جمل) ومحفّز.

**المطلوب:** نص إشعار شخصي باللغة العربية يستوفي الشروط أعلاه."""
    return prompt

def _check_content_style_match(content_type, learning_style):
    """Check if content type matches learning style preference"""
    # Define mappings between content types and learning styles
    content_style_mapping = {
        'قصة': 'نصي',
        'نص': 'نصي', 
        'مقال': 'نصي',
        'فيديو': 'فيديو',
        'صورة': 'صورة',
        'رسم': 'صورة',
        'تمرين': 'نصي'  # Assuming text-based exercises
    }
    
    return content_style_mapping.get(content_type, '') == learning_style

def create_notification_prompt(goal, student):
    """
    Public interface for creating notification prompts
    
    Args:
        goal (dict): Contains 'content_type' and 'content_name'
        student (tuple): (name, age, country, interests, performance, 
                         preferred_time, religious_awareness, learning_style)
    
    Returns:
        str: Formatted prompt for generating personalized notifications
    """
    return __build_prompt__(goal, student)

