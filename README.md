<h1> Interactive Hand Gesture Control System </h1>

<h3> Istruzioni Docker </h3>
Per eseguire l’applicazione dovrà prima essere costruita l’immagine tramite il comando: <br><br>
<strong><i> docker build -t nomeapp . </i></strong> <br><br>

Successivamente va creato il container: <br><br>
<strong><i> docker run -p porta_host:5000 -v nome_volume:/app/volume --name nome_container app </i></strong> <br><br>
Il parametro porta_host è la porta con cui si accede al servizio e compone l’url nel modo http://localhost:porta_host <br>
Per lo sviluppo è stato utilizzato porta_host = 8000 <br>
nome_container e nome_volume sono i nomi che si vuole dare al container e al volume. <br>

Dalle esecuzioni successive alla prima basterà semplicemente eseguire: <br><br>
<strong><i> docker start nome_container </i></strong> <br><br>
Per interrompere il servizio invece: <br><br>
<strong><i> docker stop nome_container </i></strong> <br><br>


<h3> Pagina Principale </h3>
Qui è possibile giocare a Snake con i gesti specificati in essa. <br>
Dopo aver dato il permesso di accesso alla videocamera viene mostrato il video
su di esso verranno disegnati i Landmark di eventuali mani rilevate:<br>
<img width="222" height="222" alt="Screenshot 2025-10-25 174339" src="https://github.com/user-attachments/assets/9b7f9ed7-2dfb-4b21-91c6-e8c9c356294e" />
<br><br>
Grazie ai comandi seguenti è possibile interagire col gioco Snake: <br>
<img width="1917" height="419" alt="Screenshot 2025-10-25 162811" src="https://github.com/user-attachments/assets/45c879c3-d42e-4180-898d-67a57cede1cf" />
<br><br>
<h3> Dataset </h3>
Accedere all'url <strong>http://localhost:porta/dataset</strong> permette di ampliare il dataset specificando quale gesto sta venendo aggiunto <br>
Premere i seguenti pulsanti in base a quale mano si sta usando: <br>
<img width="396" height="252" alt="Screenshot 2025-10-25 162932" src="https://github.com/user-attachments/assets/7a0bd80c-ddc2-4f75-9545-bb5a6f345321" /> <br>
Verrà attivata la videocamera per 3 secondi e i frame catturati verranno salvati/aggiunti nel file dataset.csv nel volume definito alla creazione dell'immagine.
