import json
from django.core.management.base import BaseCommand
from users.models import Question, User

class Command(BaseCommand):
    help = 'Seeds the database with level-specific questions'

    def handle(self, *args, **options):
        questions = [
            # Beginner (15)
            {"level": "Beginner", "text": "Which word is a noun?", "options": ["run", "happy", "dog", "quickly"], "correct_answer": "dog"},
            {"level": "Beginner", "text": "Choose the correct sentence:", "options": ["She don't like apples.", "She doesn't likes apples.", "She doesn't like apples.", "She do not likes apples."], "correct_answer": "She doesn't like apples."},
            {"level": "Beginner", "text": "What is the plural of 'child'?", "options": ["childs", "childrens", "children", "childes"], "correct_answer": "children"},
            {"level": "Beginner", "text": "Complete the sentence: 'I ___ to the store yesterday.'", "options": ["go", "goes", "went", "gone"], "correct_answer": "went"},
            {"level": "Beginner", "text": "Which sentence is correct?", "options": ["I have 20 years old.", "I am 20 years old.", "I am 20 years.", "I has 20 years old."], "correct_answer": "I am 20 years old."},
            {"level": "Beginner", "text": "What is the opposite of 'hot'?", "options": ["warm", "cold", "boiling", "sunny"], "correct_answer": "cold"},
            {"level": "Beginner", "text": "Choose the correct article: 'I saw ___ elephant at the zoo.'", "options": ["a", "an", "the", "no article"], "correct_answer": "an"},
            {"level": "Beginner", "text": "Which one is a color?", "options": ["Apple", "Blue", "Car", "Dog"], "correct_answer": "Blue"},
            {"level": "Beginner", "text": "Complete: 'She is ___ than her brother.'", "options": ["tall", "taller", "tallest", "more tall"], "correct_answer": "taller"},
            {"level": "Beginner", "text": "Which is correct?", "options": ["He play tennis.", "He plays tennis.", "He playing tennis.", "He is play tennis."], "correct_answer": "He plays tennis."},
            {"level": "Beginner", "text": "Where ___ you from?", "options": ["is", "am", "are", "do"], "correct_answer": "are"},
            {"level": "Beginner", "text": "I ___ breakfast at 8 AM every day.", "options": ["eats", "eat", "eating", "ate"], "correct_answer": "eat"},
            {"level": "Beginner", "text": "They ___ watching TV now.", "options": ["is", "am", "are", "be"], "correct_answer": "are"},
            {"level": "Beginner", "text": "What is the past tense of 'see'?", "options": ["seed", "saw", "seen", "seeing"], "correct_answer": "saw"},
            {"level": "Beginner", "text": "Choose the correct spelling:", "options": ["Buceutiful", "Beautiful", "Beutiful", "Beautifull"], "correct_answer": "Beautiful"},
            
            # Intermediate (15)
            {"level": "Intermediate", "text": "Choose the correct sentence:", "options": ["If I will have money, I will buy a car.", "If I have money, I will buy a car.", "If I had money, I will buy a car.", "If I have money, I would buy a car."], "correct_answer": "If I have money, I will buy a car."},
            {"level": "Intermediate", "text": "What does 'break the ice' mean?", "options": ["To smash frozen water", "To make people feel more comfortable", "To start a fight", "To feel very cold"], "correct_answer": "To make people feel more comfortable"},
            {"level": "Intermediate", "text": "Complete: 'I have been living here ___ 2015.'", "options": ["since", "for", "in", "from"], "correct_answer": "since"},
            {"level": "Intermediate", "text": "Which word is an adverb?", "options": ["quick", "quickly", "quicker", "quickness"], "correct_answer": "quickly"},
            {"level": "Intermediate", "text": "Complete: 'She ___ finished her homework by the time we arrived.'", "options": ["has", "have", "had", "was"], "correct_answer": "had"},
            {"level": "Intermediate", "text": "What is a synonym for 'essential'?", "options": ["optional", "unnecessary", "crucial", "minor"], "correct_answer": "crucial"},
            {"level": "Intermediate", "text": "Which sentence is passive?", "options": ["The dog bit the man.", "The man was bitten by the dog.", "The man is biting the dog.", "The dog has bitten the man."], "correct_answer": "The man was bitten by the dog."},
            {"level": "Intermediate", "text": "Complete: 'I look forward ___ you.'", "options": ["to see", "to seeing", "seeing", "for seeing"], "correct_answer": "to seeing"},
            {"level": "Intermediate", "text": "Which means 'to give up'?", "options": ["Carry on", "Surrender", "Keep going", "Start over"], "correct_answer": "Surrender"},
            {"level": "Intermediate", "text": "Complete: 'He suggested ___ a movie.'", "options": ["to watch", "watching", "watch", "watched"], "correct_answer": "watching"},
            {"level": "Intermediate", "text": "What is the past participle of 'write'?", "options": ["wrote", "writed", "written", "writing"], "correct_answer": "written"},
            {"level": "Intermediate", "text": "Choose the correct relative pronoun: 'The man ___ car was stolen.'", "options": ["who", "which", "whose", "whom"], "correct_answer": "whose"},
            {"level": "Intermediate", "text": "He asked me what time ___.", "options": ["was it", "it was", "is it", "it is"], "correct_answer": "it was"},
            {"level": "Intermediate", "text": "Complete: 'Unless you hurry, you ___ miss the train.'", "options": ["will", "won't", "would", "do"], "correct_answer": "will"},
            {"level": "Intermediate", "text": "What does 'piece of cake' mean?", "options": ["A dessert", "Very difficult", "Very easy", "Expensive"], "correct_answer": "Very easy"},
            
            # Advanced (15)
            {"level": "Advanced", "text": "Which of these is a subjunctive mood sentence?", "options": ["I was happy.", "I suggest that he go.", "She goes to school.", "They are playing."], "correct_answer": "I suggest that he go."},
            {"level": "Advanced", "text": "What does 'ephemeral' mean?", "options": ["Lasting forever", "Short-lived", "Very heavy", "Extremely loud"], "correct_answer": "Short-lived"},
            {"level": "Advanced", "text": "Complete: 'Hardly ___ when the phone rang.'", "options": ["had I entered", "I had entered", "I entered", "did I enter"], "correct_answer": "had I entered"},
            {"level": "Advanced", "text": "Which sentence uses an inversion correctly?", "options": ["Never I have seen such a mess.", "Never have I seen such a mess.", "I never have seen such a mess.", "Have I never seen such a mess."], "correct_answer": "Never have I seen such a mess."},
            {"level": "Advanced", "text": "What is the meaning of 'ubiquitous'?", "options": ["Rare", "Found everywhere", "Expensive", "Useless"], "correct_answer": "Found everywhere"},
            {"level": "Advanced", "text": "Complete: 'If only I ___ studied harder for the exam.'", "options": ["have", "had", "did", "was"], "correct_answer": "had"},
            {"level": "Advanced", "text": "Which word is an oxymoron?", "options": ["Deafening silence", "Loud noise", "Bright light", "Dark night"], "correct_answer": "Deafening silence"},
            {"level": "Advanced", "text": "Complete: 'By next year, I ___ working here for a decade.'", "options": ["will be", "will have been", "would be", "have been"], "correct_answer": "will have been"},
            {"level": "Advanced", "text": "What does 'to play devil's advocate' mean?", "options": ["To argue just for the sake of debate", "To do something evil", "To win an argument easily", "To agree with everyone"], "correct_answer": "To argue just for the sake of debate"},
            {"level": "Advanced", "text": "Complete: 'Not until she left ___ how much I loved her.'", "options": ["I realized", "did I realize", "had I realized", "I had realized"], "correct_answer": "did I realize"},
            {"level": "Advanced", "text": "What does 'mitigate' mean?", "options": ["To worsen", "To make less severe", "To ignore", "To copy"], "correct_answer": "To make less severe"},
            {"level": "Advanced", "text": "Which is an example of a mixed conditional?", "options": ["If it rains, we will stay home.", "If I had studied, I would have passed.", "If I had won the lottery, I would be rich now.", "If I were rich, I would buy a boat."], "correct_answer": "If I had won the lottery, I would be rich now."},
            {"level": "Advanced", "text": "Complete: 'She was on the verge ___ tears.'", "options": ["of", "to", "with", "for"], "correct_answer": "of"},
            {"level": "Advanced", "text": "What does 'eloquent' mean?", "options": ["Fluent and persuasive in speaking", "Clumsy and awkward", "Quiet and shy", "Angry and hostile"], "correct_answer": "Fluent and persuasive in speaking"},
            {"level": "Advanced", "text": "Complete: 'It is imperative that the letter ___ sent immediately.'", "options": ["is", "was", "be", "has been"], "correct_answer": "be"},
        ]

        Question.objects.all().delete()
        
        objects_to_create = []
        for q in questions:
            objects_to_create.append(Question(
                text=q["text"],
                level=q["level"],
                options=q["options"],
                correct_answer=q["correct_answer"]
            ))
            
        Question.objects.bulk_create(objects_to_create)
        self.stdout.write(self.style.SUCCESS(f'Successfully seeded {len(objects_to_create)} level-specific questions.'))
