<?php
// Karta „Dzień przed meczem” (Player's Code) — trwały link:
// https://secondcoach.pl/karta-dzien-przed-meczem.pdf
// Serwer nazwa.pl tylko pobiera main i serwuje dist/ (bez build.py),
// a binarnego PDF nie da się wypchnąć przez konektor GitHuba Muse,
// więc PDF jest w repo jako base64 i dekodowany tutaj przy żądaniu.
// Reguła w .htaccess kieruje adres .pdf na ten skrypt, dopóki
// w dist/ nie ma prawdziwego pliku PDF (np. po lokalnym buildzie).
$b64 = __DIR__ . '/karta-dzien-przed-meczem.pdf.b64';
if (!is_readable($b64)) {
    http_response_code(404);
    exit;
}
$pdf = base64_decode(file_get_contents($b64), true);
if ($pdf === false || strpos($pdf, '%PDF') !== 0) {
    http_response_code(500);
    exit;
}
header('Content-Type: application/pdf');
header('Content-Disposition: inline; filename="karta-dzien-przed-meczem.pdf"');
header('Content-Length: ' . strlen($pdf));
header('Cache-Control: public, max-age=86400');
echo $pdf;
