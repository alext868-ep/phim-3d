# Canh phiên thợ chạy đêm: cứ 15 phút, phiên nào đã hết lượt thì giao "tiếp tục" cho đúng phiên đó.
# Chạy: Start-Process powershell -WindowStyle Hidden -ArgumentList '-NoProfile','-File','<tệp này>'
param([int]$Gio = 10)
$goc = 'C:\Users\Administrator\Documents\hung-tx\phim-addons'
$log = Join-Path $goc 'phien\canh-phien.log'
$ds = @(
  @{ ten = 'phim-kb';        mau = 'kich-ban|tiep-tuc-kb';      de = 'phien\tiep-tuc-kb.txt';        tieude = 'Tiep tuc kich ban' },
  @{ ten = 'phim-3d';        mau = 'thu-3d-|tiep-tuc-3d';       de = 'phien\tiep-tuc-3d.txt';        tieude = 'Tiep tuc shot + giong' },
  @{ ten = 'phim-my-thuat';  mau = 'my-thuat';                  de = 'phien\tiep-tuc-my-thuat.txt';  tieude = 'Tiep tuc nang tam hinh anh' },
  @{ ten = 'phim-kien-truc'; mau = 'kien-truc';                 de = 'phien\tiep-tuc-kien-truc.txt'; tieude = 'Tiep tuc kien truc boi canh' },
  @{ ten = 'phim-canh-danh'; mau = 'canh-danh';                 de = 'phien\tiep-tuc-canh-danh.txt'; tieude = 'Tiep tuc canh danh' },
  @{ ten = 'phim-am-thanh';  mau = 'am-thanh';                  de = 'phien\tiep-tuc-am-thanh.txt';  tieude = 'Tiep tuc am thanh' },
  @{ ten = 'phim-dien-xuat'; mau = 'dien-xuat';                 de = 'phien\tiep-tuc-dien-xuat.txt'; tieude = 'Tiep tuc dien xuat' },
  @{ ten = 'phim-dung-phim'; mau = 'dung-phim';                 de = 'phien\tiep-tuc-dung-phim.txt'; tieude = 'Tiep tuc dung phim' },
  @{ ten = 'phim-review';    mau = 'review-toan-dien';          de = 'phien\review-toan-dien.txt';   tieude = 'Review toan dien 14 mat' }
)
$han = (Get-Date).AddHours($Gio)
while ((Get-Date) -lt $han) {
  $dong = Get-CimInstance Win32_Process | Where-Object { $_.Name -in 'cmd.exe','powershell.exe' -and $_.CommandLine -match 'phim-addons\\phien\\' -and $_.CommandLine -notmatch 'canh-phien' }
  foreach ($p in $ds) {
    $dangChay = $dong | Where-Object { $_.CommandLine -match $p.mau }
    if (-not $dangChay) {
      "$(Get-Date -Format 'dd/MM HH:mm') giao tiep $($p.ten)" | Add-Content -Encoding utf8 $log
      & powershell -NoProfile -File C:\Users\Administrator\claude-tele\chay-phien.ps1 -Prompt (Join-Path $goc $p.de) -Title $p.tieude -Name $p.ten -Cwd $goc | Out-Null
      Start-Sleep -Seconds 20
    }
  }
  Start-Sleep -Seconds 900
}
"$(Get-Date -Format 'dd/MM HH:mm') het gio canh" | Add-Content -Encoding utf8 $log
