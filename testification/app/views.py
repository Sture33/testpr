from django.shortcuts import render, redirect

from .models import Question, TestMother


# Create your views here.
def main(request):
    data = TestMother.objects.all()
    return render(request, 'index.html', {'data': data})


def testmotherpage(request, id):
    mother = TestMother.objects.get(pk=id)
    daughter_questions = Question.objects.filter(mother=id)

    return render(request, 'mother.html', {'mother': mother, "list": daughter_questions})

def createTestMother(request):
    if request.method == 'POST':
        title = request.POST['title']
        TestMother.objects.create(title=title)
    return redirect('main')

def create(request):
    if request.method == 'POST':
        question = request.POST['question']
        answer_a = request.POST['answer_a']
        answer_b = request.POST['answer_b']
        answer_c = request.POST['answer_c']
        answer_d = request.POST['answer_d']

        testmother =TestMother.objects.get(pk=request.POST['mother'])

        Question.objects.create(question_text=question, answer_a=answer_a, answer_b=answer_b, answer_c=answer_c, answer_d=answer_d, mother=testmother)
    return redirect('testmother', id=testmother.id)