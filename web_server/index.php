<!DOCTYPE html>
<html lang="cs">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Nahrát fotky</title>
    <style>
        /* ===== ZÁKLADNÍ NASTAVENÍ ===== */
        body {
            margin: 0;
            padding: 0;
            font-family: "Segoe UI", "Roboto", "Ubuntu", "Helvetica Neue", sans-serif;
            background: #f4f4f4;
            color: #333;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            min-height: 100vh;
        }

        h2 {
            margin-bottom: 1rem;
            color: #222;
            text-align: center;
            font-size: 1.8rem;
        }

        /* ===== FORMULÁŘ ===== */
        form {
            background: #fff;
            padding: 2rem;
            border-radius: 10px;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
            max-width: 400px;
            width: calc(90% - 2rem);
            display: flex;
            flex-direction: column;
            align-items: center;
        }

        label {
            font-weight: 600;
            margin-bottom: 0.8rem;
            font-size: 1rem;
        }

        input[type="file"] {
            margin: 0.8rem 0;
            padding: 0.5rem;
            width: 100%;
            border: 1px solid #ccc;
            border-radius: 6px;
            background: #fafafa;
            cursor: pointer;
        }

        input[type="submit"] {
            background: #0078d7;
            color: white;
            border: none;
            padding: 0.8rem 1.5rem;
            border-radius: 6px;
            font-size: 1rem;
            cursor: pointer;
            transition: background 0.3s ease;
            margin-top: 1rem;
        }

        input[type="submit"]:hover {
            background: #005fa3;
        }

        /* ===== RESPONSIVNÍ DESIGN ===== */
        @media (max-width: 480px) {
            form {
                padding: 1.5rem;
            }

            h2 {
                font-size: 1.5rem;
            }

            input[type="submit"] {
                width: 100%;
            }
        }
    </style>
</head>
<body>
    <h2>Nahrát fotky</h2>
    <form action="upload.php" method="post" enctype="multipart/form-data">
        Vyber fotky:
        <input type="file" name="filesToUpload[]" multiple accept="image/*">
        <input type="submit" value="Nahrát" name="submit">
    </form>
</body>
</html>
