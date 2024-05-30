<!-- #region -->
# Übungen zu lab06

In diesem Teil habt ihr die Möglichkeit, euch individuell in der Thematik zu vertiefen. Unterhalb findet ihr Aufgaben, die auf dem aufbauen, was wir in der Session gemeinsam besprochen haben. Die Aufgaben sind grob in drei Gruppen – Einfach, Mittel, Herausfordernd – unterteilt.

Falls Ihr eine Idee für eine Aufgabe habt, die Ihr gerne bearbeiten möchtet, könnt Ihr mir die Idee gerne schicken und wir nehmen sie hier mit auf.

 ## Aufgabe 0: Datenethik
 Welche ethischen Probleme können bei der Anwendung von Bildklassifizierungsalgorithmen auftreten. Lest dazu die folgenden Artikel [Link1](https://www.wired.com/story/best-algorithms-struggle-recognize-black-faces-equally/) and [Link2](https://www.theverge.com/2018/1/12/16882408/google-racist-gorillas-photo-recognition-algorithm-ai) bzw. bei Interesse und Zeit folgenden Kurs durch [ethics.fast.ai](https://ethics.fast.ai/)

## Aufgabe 1a: Transfer Learning 1 (<span style="color:#98c235;">Einfach</span>)
Nehmt euch ein anderes vorgefertigtes CNN (anstelle von MobileNet) und macht euch mit diesem Netz vertraut. Nutzt hierzu z.B. die [Dokumentation von Tensorflow](https://www.tensorflow.org/api_docs/python/tf/keras/applications). Wendet dieses Netz auf einen unserer Bilddatensätze (Fashion MNIST, MNIST, CIFAR-10) an.

## Aufgabe 1b: Transfer Learning 2 (<span style="color:#ED7D31;">Mittel</span>)
Um ein Transfer-Learning Modell weiter zu verbessern, kann auch weitere Layer des Basis-Networks retrainieren. Das nennt man **Fine-tuning**. Nehmt euch das Transfer-Learning Modell aus unserer gemeinsamen Lektion und macht nun einige der letzten Layer des Basis-Modells trainable. Trainiert anschließend euer Modell neu und dokumentiert eure Beobachtungen. Wird die Genauigkeit besser?

## Aufgabe 1c: Transfer Learning 3 (<span style="color:#d5042a;">Herausfordernd</span>)
Beschafft euch selbstständig einen Datensatz an Bildern die ihr klassifizieren wollt und baut ein Deep Learnig Modell mittels Transfer-Learning für das Problem. Sammelt dafür um die 100 Bilder als Trainingssatz und um die 50 Bilder als Test-Datensatz. Trainiert euer Modell und probiert es anschließend an ein paar Beispielen aus.


## Aufgabe 2: Suchmaschine (<span style="color:#ED7D31;">Mittel</span>)
Baut eine semantische Suchmaschine zu einem Thema und Datensatz eurer Wahl. Nutzt dabei die Techniken aus unserer Session. Tipp: Um viele Bilder effizient durchsuchen zu können bietet sich ein sog. **Approximate Nearest Neighbors Index** an (z.B. [annoy](https://github.com/spotify/annoy))


## Aufgabe 3: Emotionen detektieren (<span style="color:#ED7D31;">Mittel</span>)
Baut einen Emotionsdetektor (z.B. fröhlich/traurig) und wendet ihn auf einen Webcam-Stream an. Sammelt einen Datensatz aus dem Internet ein oder macht selbst Bilder von euch mit eurer Webcam. Gibt es dabei Probleme?


## (Sonder-) Aufgabe 4: Progressive Resizing (<span style="color:#880000;">Sehr herausfordernd</span>)

Als wir unsere CNNs (mit und ohne Transfer-Learning) trainiert haben, haben wir die Bilder immer auf eine feste Größe skaliert (z.B. 224px auf 224px). Oft sind die Bilder die man hat aber größer und man verliert Information wenn man diese Reskalierung macht. Ein Weg diese Information zu nutzen, ist das sog. **Progressive Resizing**. Die Idee hierbei ist, dass man zunächst mit kleinen Bildern startet (z.B. 48px auf 48px) und das Netz trainiert. Dann schneidet man den Eingangslayer ab und ersetzt ihn durch einen Eingangslayer für Bilder mit der doppelten Größe (z.B. 96px auf 96px) und trainiert das Netz weiter. Dies wiederholt man mehrere Male, bis man bei der gewünschten Bildergröße ankommt. Da sich mit kleinen Bildern schneller trainieren lässt und das Netz die Chance hat schon auf den kleinen Bilder die wichtigsten Merkmale zu finden, kann man dann das Modell auf den größeren Bildern sozusagen "fine-tunen".

Eure Aufgabe: Probiert **Progressive Resizing** für das Cats vs Dogs Problem aus und benutzt dabei als Grundlage den Transfer-Learning Ansatz auf Basis des MobileNets.