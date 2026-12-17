<?php
// Powiadomienie e-mail o nowym zapytaniu z formularza (Second Coach).
// Zgłoszenie i tak trafia do Supabase (tabela leads); ten plik tylko wysyła kopię na e-mail.
const TO_EMAIL   = 'damian.wojewoda@playerscode.pl';
const FROM_EMAIL = 'kontakt@secondcoach.pl';
const SITE_HOST  = 'secondcoach.pl';

header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');

function out(int $code, array $body): void { http_response_code($code); echo json_encode($body); exit; }

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') { header('Allow: POST'); out(405, ['ok' => false]); }

// Tylko żądania ze strony secondcoach.pl
$origin = parse_url($_SERVER['HTTP_ORIGIN'] ?? '', PHP_URL_HOST);
if ($origin !== SITE_HOST && $origin !== 'www.' . SITE_HOST) { out(403, ['ok' => false]); }

$raw = file_get_contents('php://input', false, null, 0, 20000);
$d = json_decode($raw ?: '', true);
if (!is_array($d)) { out(400, ['ok' => false]); }

// Pułapka na boty
if (!empty($d['website'])) { out(200, ['ok' => true]); }

$clean = function ($v, int $max): string {
    $v = is_string($v) ? $v : '';
    $v = preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/u', '', $v);
    return mb_substr(trim($v), 0, $max);
};
$name    = $clean($d['name'] ?? '', 120);
$email   = $clean($d['email'] ?? '', 200);
$role    = $clean($d['role'] ?? '', 120);
$plans   = ['individual' => 'Indywidualny Trener', 'first-team' => 'Sztab Szkoleniowy', 'academy' => 'Akademia i Klub'];
$plan    = $plans[$d['plan'] ?? ''] ?? 'nie wybrano';
$message = $clean($d['message'] ?? '', 4000);
$page    = $clean($d['page_url'] ?? '', 300);
$utm     = $clean(trim(($d['utm_source'] ?? '') . ' / ' . ($d['utm_medium'] ?? '') . ' / ' . ($d['utm_campaign'] ?? ''), ' /'), 200);

if ($name === '' || $message === '' || !filter_var($email, FILTER_VALIDATE_EMAIL) || empty($d['consent'])) {
    out(422, ['ok' => false]);
}

// Prosty limit: 1 wiadomość / 30 s oraz 10 / godz. z jednego IP
$ip   = $_SERVER['REMOTE_ADDR'] ?? '0';
$file = sys_get_temp_dir() . '/sc_rl_' . hash('sha256', $ip);
$hits = [];
if (is_file($file)) { $hits = array_filter(array_map('intval', explode(',', (string)file_get_contents($file))), fn($t) => $t > time() - 3600); }
if (count($hits) >= 10 || ($hits && max($hits) > time() - 30)) { out(429, ['ok' => false]); }
$hits[] = time();
@file_put_contents($file, implode(',', $hits), LOCK_EX);

$subject = '=?UTF-8?B?' . base64_encode('Second Coach: nowe zapytanie od ' . str_replace(["\r", "\n"], ' ', $name)) . '?=';
$body = "Nowe zapytanie ze strony secondcoach.pl\n\n"
      . "Imię i nazwisko: $name\nE-mail: $email\nRola: $role\nPlan: $plan\n"
      . "Źródło: " . ($utm !== '' ? $utm : 'bezpośrednie') . "\nStrona: $page\n\n"
      . "Wiadomość:\n$message\n";
$headers = [
    'From: Second Coach <' . FROM_EMAIL . '>',
    'Reply-To: ' . str_replace(["\r", "\n", '<', '>'], '', $email),
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=UTF-8',
    'X-Mailer: secondcoach.pl',
];
$sent = mail(TO_EMAIL, $subject, $body, implode("\r\n", $headers), '-f' . FROM_EMAIL);
out($sent ? 200 : 500, ['ok' => $sent]);
