import json

from django.conf import settings
from django.core.files.base import ContentFile
from django.core.files.storage import default_storage
from openai import OpenAI


def generate_lesson_script(topic, level):
    client = OpenAI(api_key=settings.OPENAI_API_KEY)

    response = client.responses.create(
        model=settings.OPENAI_MODEL,
        instructions=(
            'You are an English learning lesson writer. Generate clear, '
            'friendly lesson scripts for spoken English learners.'
        ),
        input=(
            f'Create a {level} level English lesson script for the topic: '
            f'"{topic}". Include a short introduction, simple explanation, '
            'examples, a short practice section, and a quick recap. Keep it '
            'ready to read aloud in 3 to 5 minutes.'
        ),
    )

    return response.output_text.strip()


def extract_vocabulary_from_script(script, level):
    client = OpenAI(api_key=settings.OPENAI_API_KEY)

    response = client.responses.create(
        model=settings.OPENAI_MODEL,
        instructions=(
            'You extract useful English vocabulary for language learners. '
            'Return only valid JSON, with no markdown or commentary.'
        ),
        input=(
            f'Extract 8 to 12 important vocabulary words for a {level} learner '
            'from this lesson script. Return a JSON array where each item has '
            'exactly these keys: "word", "meaning", "example_sentence". '
            'Keep meanings simple and example sentences natural.\n\n'
            f'Script:\n{script}'
        ),
    )

    return _parse_vocabulary_response(response.output_text)


def generate_personalized_roadmap(level, score, weak_areas, lesson_count=7):
    client = OpenAI(api_key=settings.OPENAI_API_KEY)
    weak_area_text = json.dumps(weak_areas[:5])

    response = client.responses.create(
        model=settings.OPENAI_MODEL,
        instructions=(
            'You design personalized English learning roadmaps. Return only '
            'valid JSON with no markdown or commentary.'
        ),
        input=(
            f'Create a {lesson_count}-day personalized English roadmap for a '
            f'{level} learner who scored {score}% in an assessment. Their weak '
            f'areas are: {weak_area_text}. Each lesson must use a real-world '
            'speaking scenario. Include situations such as describing parents, '
            'family background, school, work, travel, shopping, interviews, '
            'or phone conversations when relevant. Return a JSON array. Each '
            'item must have exactly these keys: "day_number", "topic", '
            '"scenario", "target_skill", "video_transcript", "vocabulary". '
            '"video_transcript" should be a clear 3-5 minute spoken lesson '
            'transcript. "vocabulary" must be an array of 5-8 objects with '
            'keys "word", "meaning", "example_sentence".'
        ),
    )

    roadmap = _parse_json_response(response.output_text)
    if not isinstance(roadmap, list):
        raise ValueError('Roadmap response must be a JSON list.')

    return roadmap


def _parse_vocabulary_response(output_text):
    vocabulary = _parse_json_response(output_text)

    if not isinstance(vocabulary, list):
        raise ValueError('Vocabulary response must be a JSON list.')

    return [
        {
            'word': item['word'].strip(),
            'meaning': item['meaning'].strip(),
            'example_sentence': item['example_sentence'].strip(),
        }
        for item in vocabulary
        if item.get('word') and item.get('meaning') and item.get('example_sentence')
    ]


def _parse_json_response(output_text):
    cleaned_text = output_text.strip()

    if cleaned_text.startswith('```'):
        cleaned_text = cleaned_text.strip('`')
        if cleaned_text.startswith('json'):
            cleaned_text = cleaned_text[4:].strip()

    return json.loads(cleaned_text)

def generate_audio_for_script(script, filename):
    client = OpenAI(api_key=settings.OPENAI_API_KEY)
    response = client.audio.speech.create(
        model="tts-1",
        voice="alloy",
        input=script
    )
    file_path = default_storage.save(f'lessons/{filename}', ContentFile(response.content))
    return f"{settings.MEDIA_URL}{file_path}"
