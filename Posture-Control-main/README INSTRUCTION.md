PROJECT INSTRUCTIONS
A posture monitoring system using a camera and a neural network

1. Purpose of the project
This project is designed to monitor a person's posture while sitting at a computer.
The program monitors the position of the user's shoulders through a webcam and beeps if the person starts to sit crookedly.

2. How the program works
The work of the program consists of the following stages:

1. The camera captures the video stream in real time
2. The MediaPipe neural network determines the position of the human body
3. The left and right shoulder are analyzed from all points of the body.
4. If one shoulder is noticeably higher than the other, it is assumed that the user is sitting unevenly.
5. In case of violation of posture, the "punishment music" is turned on
6. As soon as the user straightens up, the music automatically turns off.

3. The technologies used

Python
It is used as the main programming language of the project.

OpenCV
Responsible for capturing images from the webcam and working with the video stream

MediaPipe
A neural network from Google used to detect a person's posture and determine the coordinates of key body points

Pygame
Used to play an audio file.

4. Installation and launch of the project

4.1 Installing Python

You must install Python version 3.8 or higher.
You can download it from the official website python.org

4.2 Installing Dependencies

After installing Python, run the command in the command prompt:

pip install opencv-python mediapipe pygame

4.3 Adding music

To the folder with the main file.You need to add any MP3 file.
The file should be called music.mp3

4.4 Launching the program

To run on the command line, run:

python main.py

5. Using the program
1) Run the program
2) Sit in front of the camera so that your shoulders are clearly visible
3) A window with the name POTUZHNO opens, where the image from the camera and the human skeleton are displayed
4) When the posture is level, the music does not play.
5) When you tilt to the side, the music turns on
6) After straightening, the music turns off automatically
7) To exit the program, press the Q key

6. Sensitivity adjustment
In the file main.py You can change the sensitivity of shoulder tilt detection.
To do this, use the parameter:

SHOULDER_THRESHOLD = 0.04

Parameter values:

0.02 — very high sensitivity, responds to the slightest tilt
0.04 is the standard value (recommended)
0.08 — low sensitivity, responds only to strong tilt

7. Project structure
The project folder contains the following files:
main.py — the main file with
the music.mp3 program code is the "punishment" audio file
README.md — project documentation

8. The internal structure of the program

8.1 Pose detection

MediaPipe identifies 33 key points of the human body.
Only two points are used in this project: the left and right shoulder.

8.2 Definition of incorrect posture

The height difference between the shoulders is calculated.
If the difference exceeds the set threshold, the posture is considered incorrect.

8.3 Music playback control

If your posture is incorrect, the music turns on.
With proper posture, the music is paused.

9. Possible project improvements
1) Adding time statistics with correct and incorrect posture
2) Setting the parameters via the graphical interface
3) Sending notifications to Telegram
4) Using different sounds for different tilt levels
5) Head and neck position detection

10. System requirements
Python version 3.8 or higher
The presence of a webcam
Operating system Windows, macOS or Linux

11. The author of the project
The project was created with care for the health of the back and proper posture.

12. License
Free use and modification of the project is allowed.
The main condition is to keep your back straight.

ЖОБАҒА АРНАЛҒАН НҰСҚАУЛЫҚ
Камера мен нейрондық желі арқылы позаны бақылау жүйесі

1. Жобаның мақсаты
Бұл жоба компьютерде отыру кезінде адамның қалпын бақылауға арналған.
Бағдарлама веб-камера арқылы пайдаланушының иығының орналасуын бақылайды және егер адам қисық отыра бастаса, дыбыстық сигнал береді.

2. Бағдарламаның жұмыс принципі
Бағдарламаның жұмысы келесі кезеңдерден тұрады:

1. Камера нақты уақыттағы бейне ағынын түсіреді
2. MediaPipe нейрондық желісі адамның дене қалпын анықтайды
3. Дененің барлық нүктелерінен сол және оң иық талданады
4. Егер бір иық екіншісінен айтарлықтай жоғары болса, пайдаланушы біркелкі емес отырады деп есептеледі
5. Позаның бұзылуы кезінде"жаза музыкасы" қосылады
6. Пайдаланушы түзетілгеннен кейін музыка автоматты түрде өшеді

3. Қолданылатын технологиялар

Python
Жобаның негізгі бағдарламалау тілі ретінде қолданылады

OpenCV
Веб-камерадан суретті түсіруге және бейне ағынымен жұмыс істеуге жауапты

MediaPipe
Адамның позасын анықтау және дененің негізгі нүктелерінің координаттарын анықтау үшін қолданылатын Google нейрондық желісі

Pygame
Дыбыстық файлды ойнату үшін қолданылады

4. Жобаны орнату және іске қосу

4.1 Python Орнату

Python 3.8 немесе одан жоғары нұсқасын орнату керек.
Сіз ресми сайттан жүктей аласыз python.org

4.2 тәуелділіктерді орнату

Python пәрмен жолына орнатылғаннан кейін пәрменді іске қосыңыз:

pip install opencv-python mediapipe pygame

4.3 музыка қосу

Файл қалтасына main.py кез-келген MP3 файлын қосу керек.
Файл music.mp3 деп аталуы керек

4.4 Бағдарламаны Іске қосу

Іске қосу пәрмен жолында іске қосу үшін:

python main.py

5. Бағдарламаны пайдалану
1) бағдарламаны іске қосыңыз
2) камераның алдында отырыңыз, сонда иықтар айқын көрінеді
3) potuzhno деп аталатын терезе ашылады, онда камера кескіні мен адамның қаңқасы көрсетіледі
4) тегіс қалыпта музыка ойнатылмайды
5) бүйірге еңкейген кезде музыка қосылады
6) түзетілгеннен кейін музыка автоматты түрде өшеді
7) бағдарламадан шығу үшін Q пернесін басыңыз

6. Сезімталдықты орнату
Файлда main.py иықтың қисаюын анықтау сезімталдығын өзгертуге болады.
Ол үшін параметр қолданылады:

SHOULDER_THRESHOLD = 0.04

Параметр мәндері:

0.02-өте жоғары сезімталдық, ең аз көлбеуге жауап береді
0.04 - стандартты мән (ұсынылады)
0.08-төмен сезімталдық, тек қатты бейімділікке жауап береді

7. Жобаның құрылымы
Жоба қалтасында келесі файлдар бар:
main.py -бағдарлама коды бар негізгі файл
music. mp3 — "жазалау"дыбыстық файлы
README.md -жобаның құжаттамасы

8. Бағдарламаның ішкі құрылымы

8.1 позаны анықтау

MediaPipe адам денесінің 33 негізгі нүктесін анықтайды.
Бұл жоба тек екі нүктені пайдаланады: сол және оң иық.

8.2 дұрыс емес позаны анықтау

Иықтар арасындағы биіктік айырмашылығы есептеледі.
Егер айырмашылық белгіленген шектен асып кетсе, қалып дұрыс емес деп саналады.

8.3 музыканы ойнатуды басқару

Дұрыс емес қалыпта музыка қосылады.
Дұрыс қалыпта музыка кідіртіледі.

9. Жобаны жақсарту мүмкіндігі
1) дұрыс және дұрыс емес қалыпта уақыт статистикасын қосу
2) графикалық интерфейс арқылы параметрлерді теңшеу
3) Telegram-ға хабарламалар жіберу
4) әр түрлі көлбеу деңгейлері үшін әр түрлі дыбыстарды қолдану
5) бас пен мойынның орналасуын анықтау

10. Жүйелік талаптар
Python 3.8 немесе одан жоғары нұсқасы
Веб-камераның болуы
Windows, macOS немесе Linux операциялық жүйесі

11. Жоба мақсаты
Жоба арқа денсаулығы мен дұрыс қалыпта болу үшін жасалған.

12. Лицензия
Жобаны еркін пайдалануға және өзгертуге рұқсат етіледі.
Негізгі шарт-арқаңызды тегіс ұстау


ИНСТРУКЦИЯ К ПРОЕКТУ
Система контроля осанки с помощью камеры и нейросети

1. Назначение проекта
Данный проект предназначен для контроля осанки человека во время сидения за компьютером.
Программа отслеживает положение плеч пользователя через веб-камеру и подаёт звуковой сигнал, если человек начинает сидеть криво.

2. Принцип работы программы
Работа программы состоит из следующих этапов:

1. Камера захватывает видеопоток в реальном времени
2. Нейросеть MediaPipe определяет положение тела человека
3. Из всех точек тела анализируются левое и правое плечо
4. Если одно плечо находится заметно выше другого, считается, что пользователь сидит неровно
5. При нарушении осанки включается «музыка наказания»
6. Как только пользователь выпрямляется, музыка автоматически отключается

3. Используемые технологии

Python
Используется как основной язык программирования проекта

OpenCV
Отвечает за захват изображения с веб-камеры и работу с видеопотоком

MediaPipe
Нейросеть от Google, применяемая для детекции позы человека и определения координат ключевых точек тела

Pygame
Используется для воспроизведения звукового файла

4. Установка и запуск проекта

4.1 Установка Python

Необходимо установить Python версии 3.8 или выше.
Скачать можно с официального сайта python.org

4.2 Установка зависимостей

После установки Python в командной строке выполнить команду:

pip install opencv-python mediapipe pygame

4.3 Добавление музыки

В папку с файлом main.py нужно добавить любой MP3-файл.
Файл должен называться music.mp3

4.4 Запуск программы

Для запуска в командной строке выполнить:

python main.py

5. Использование программы
1) Запустите программу
2) Сядьте перед камерой так, чтобы были хорошо видны плечи
3) Откроется окно с названием POTUZHNO, где отображается изображение с камеры и скелет человека
4) При ровной осанке музыка не воспроизводится
5) При наклоне в сторону музыка включается
6) После выпрямления музыка автоматически выключается
7) Для выхода из программы нажмите клавишу Q

6. Настройка чувствительности
В файле main.py можно изменить чувствительность определения наклона плеч.
Для этого используется параметр:

SHOULDER_THRESHOLD = 0.04

Значения параметра:

0.02 — очень высокая чувствительность, реагирует на малейший наклон
0.04 — стандартное значение (рекомендуется)
0.08 — низкая чувствительность, реагирует только на сильный наклон

7. Структура проекта
Папка проекта содержит следующие файлы:
main.py — основной файл с кодом программы
music.mp3 — звуковой файл «наказания»
README.md — документация проекта

8. Внутреннее устройство программы

8.1 Детекция позы

MediaPipe определяет 33 ключевые точки тела человека.
В рамках данного проекта используются только две точки: левое и правое плечо.

8.2 Определение неправильной осанки

Вычисляется разница по высоте между плечами.
Если разница превышает установленный порог, осанка считается неправильной.

8.3 Управление воспроизведением музыки

При неправильной осанке музыка включается.
При правильной осанке музыка ставится на паузу.

9. Возможные улучшения проекта
1) Добавление статистики времени с правильной и неправильной осанкой
2) Настройка параметров через графический интерфейс
3) Отправка уведомлений в Telegram
4) Использование разных звуков для разных уровней наклона
5) Детекция положения головы и шеи

10. Системные требования
Python версии 3.8 или выше
Наличие веб-камеры
Операционная система Windows, macOS или Linux

11. Автор проекта
Проект создан с заботой о здоровье спины и правильной осанке.

12. Лицензия
Разрешается свободное использование и модификация проекта.
Главное условие — держать спину ровно 
