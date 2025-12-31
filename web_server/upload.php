<head>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
</head>
<body>
<?php
error_reporting(E_ALL);
ini_set('display_errors', 1);

$target_dir = "uploads/";
if (!is_dir($target_dir)) {
    mkdir($target_dir, 0755, true);
}

// Zpracování více souborů
if (isset($_FILES['filesToUpload'])) {
    $files = $_FILES['filesToUpload'];
    $uploadSuccess = true;
    $messages = [];

    // Procházení všech souborů
    for ($i = 0; $i < count($files['name']); $i++) {
        $target_file = $target_dir . basename($files['name'][$i]);

        // Kontrola, zda byl soubor správně nahrán
        if ($files['error'][$i] === UPLOAD_ERR_OK) {
            if (move_uploaded_file($files['tmp_name'][$i], $target_file)) {
                $messages[] = "Soubor ". htmlspecialchars($files['name'][$i]) . " byl nahrán.";
            } else {
                $messages[] = "Soubor ". htmlspecialchars($files['name'][$i]) . " se nepodařilo nahrát.";
                $uploadSuccess = false;
            }
        } else {
            $messages[] = "Chyba u souboru ". htmlspecialchars($files['name'][$i]) . ": " . $files['error'][$i];
            $uploadSuccess = false;
        }
    }

    // Výpis všech zpráv
    foreach ($messages as $message) {
        echo $message . "<br>";
    }

    if ($uploadSuccess) {
        echo "Všechny soubory byly úspěšně nahrány.";
    }
} else {
    echo "Nebyly vybrány žádné soubory.";
}
?>
