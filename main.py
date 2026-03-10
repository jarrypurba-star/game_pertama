import pygame
import random
import sys

# Inisialisasi Pygame
pygame.init()
pygame.mixer.init()

# Ukuran layar
LEBAR = 800
TINGGI = 600

# Buat layar game
layar = pygame.display.set_mode((LEBAR, TINGGI))
pygame.display.set_caption("Game Penghilang Lapar")

# Warna
PUTIH = (255, 255, 255)
HITAM = (0, 0, 0)
MERAH = (255, 0, 0)
BIRU = (0, 0, 255)
KUNING = (255, 255, 0)

# LOAD BACKGROUND
try:
    background = pygame.image.load('pexels-luisdelrio-15286.jpg')
    background = pygame.transform.scale(background, (LEBAR, TINGGI))
    pake_bg = True
    print("Background berhasil dimuat!")
except:
    pake_bg = False
    print("Background gak ditemukan, pake warna putih")

# DAFTAR MUSIK (ISI SESUAI FILE LO)
daftar_musik = [
    'blackbox-black-box-retro-2short-form-bgm-486336.mp3',      # Ganti dengan nama file lagu lo
    'domartistudios-magical-wizard-school-orchestral-fantasy-488126.mp3'      # Ganti dengan nama file lagu lo
]

# Fungsi buat ganti musik random
def ganti_musik():
    if not daftar_musik:
        return
    musik_dipilih = random.choice(daftar_musik)
    try:
        pygame.mixer.music.load(musik_dipilih)
        pygame.mixer.music.set_volume(0.7)
        pygame.mixer.music.play(-1)
        print(f"Musik {musik_dipilih} berhasil dimuat!")
    except:
        print(f"File musik {musik_dipilih} gak ditemukan, lanjut tanpa suara")

# Panggil musik pertama kali
ganti_musik()

# Pemain
pemain_x = LEBAR // 2
pemain_y = TINGGI - 60
pemain_lebar = 50
pemain_tinggi = 50
pemain_kecepatan = 7

# Musuh
jumlah_musuh = 5
musuh = []
for i in range(jumlah_musuh):
    musuh_baru = {
        'x': random.randint(0, LEBAR - 50),
        'y': random.randint(-500, -50),
        'lebar': 50,
        'tinggi': 50,
        'kecepatan': random.randint(3, 8)
    }
    musuh.append(musuh_baru)

# Koin
koin = []
for i in range(3):
    koin_baru = {
        'x': random.randint(0, LEBAR - 30),
        'y': random.randint(-300, -30),
        'lebar': 30,
        'tinggi': 30,
        'kecepatan': 4,
        'aktif': True
    }
    koin.append(koin_baru)

# Skor dan level
skor = 0
level = 1
font = pygame.font.Font(None, 36)

# Game loop
running = True
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.mixer.music.stop()
    
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and pemain_x > 0:
        pemain_x -= pemain_kecepatan
    if keys[pygame.K_RIGHT] and pemain_x < LEBAR - pemain_lebar:
        pemain_x += pemain_kecepatan
    if keys[pygame.K_UP] and pemain_y > 0:
        pemain_y -= pemain_kecepatan
    if keys[pygame.K_DOWN] and pemain_y < TINGGI - pemain_tinggi:
        pemain_y += pemain_kecepatan
    
    for m in musuh:
        m['y'] += m['kecepatan']
        
        if m['y'] > TINGGI:
            m['y'] = random.randint(-500, -50)
            m['x'] = random.randint(0, LEBAR - 50)
            skor += 1
        
        if (pemain_x < m['x'] + m['lebar'] and
            pemain_x + pemain_lebar > m['x'] and
            pemain_y < m['y'] + m['tinggi'] and
            pemain_y + pemain_tinggi > m['y']):
            print(f"GAME OVER! Skor akhir: {skor}")
            pygame.mixer.music.stop()
            running = False
    
    for k in koin:
        if k['aktif']:
            k['y'] += k['kecepatan']
            
            if k['y'] > TINGGI:
                k['y'] = random.randint(-300, -30)
                k['x'] = random.randint(0, LEBAR - 30)
            
            if (pemain_x < k['x'] + k['lebar'] and
                pemain_x + pemain_lebar > k['x'] and
                pemain_y < k['y'] + k['tinggi'] and
                pemain_y + pemain_tinggi > k['y']):
                skor += 5
                k['y'] = random.randint(-300, -30)
                k['x'] = random.randint(0, LEBAR - 30)
    
    if skor > 0 and skor // 20 + 1 > level:
        level = skor // 20 + 1
        musuh_baru = {
            'x': random.randint(0, LEBAR - 50),
            'y': random.randint(-500, -50),
            'lebar': 50,
            'tinggi': 50,
            'kecepatan': random.randint(3, 8) + level
        }
        musuh.append(musuh_baru)
    
    if pake_bg:
        layar.blit(background, (0, 0))
    else:
        layar.fill(PUTIH)
    
    pygame.draw.rect(layar, BIRU, (pemain_x, pemain_y, pemain_lebar, pemain_tinggi))
    
    for m in musuh:
        pygame.draw.rect(layar, MERAH, (m['x'], m['y'], m['lebar'], m['tinggi']))
    
    for k in koin:
        if k['aktif']:
            pygame.draw.rect(layar, KUNING, (k['x'], k['y'], k['lebar'], k['tinggi']))
    
    teks_skor = font.render(f"Skor: {skor}", True, PUTIH)
    teks_level = font.render(f"Level: {level}", True, PUTIH)
    layar.blit(teks_skor, (10, 10))
    layar.blit(teks_level, (10, 50))
    
    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()