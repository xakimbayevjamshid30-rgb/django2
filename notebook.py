# 1-birinchi bolib app failga yukalshg uchun birinchi views.py ochiladio
# 
# from django.shortrcuts import render
# from .madels import Teachers
# 
# def ustozlar(request):
# ustozalr=Teachers.object.all()
# return render(request,'main.html' ,{'ustozlar':ustozlar0})
#2-keyibn esa urls.py yaratib olamizv va uning yozilish code si
#2-from django.urls import path
# from.import views
# 
# urlpatterns=[
# path("",views.ustoz,name='ustoz')
# ] 
#3-asosiy pakkaga otib seting degan file den  <   'dirs':[BASE_dir / 'tempaltees']    > deb yozish kerak
# 4-<section class="teachers">
# {% for ustoz in ustozlar %}
# <div class="card">
# <img src="teacher1.jpg"alt="ustozlar">
# <h2>{{ustoz.teacher_name}}<h2>
# <h3>{{ustoz.teacher_age}}<h3>
# <h3>{{ustoz.teacher_subject}}<h3>
# <p>HTML, css,javascript va REacet boyicha 5yilik tarjibaga ega mental.</p>
# <div>
# {% endfor %}