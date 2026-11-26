import time
import tkinter as tk
from tkinter import filedialog, messagebox
import pygame

# Initializam mixerul Pygame
pygame.mixer.init()


class AudioMixerApp:

  def __init__(self, root):
    self.root = root
    self.root.title('Consola de Mixaj Audio - Python')
    self.root.geometry('480x480')
    self.root.config(bg='#2b2b2b')

    self.is_playing = False
    self.track1 = None
    self.track2 = None
    self.start_time = 0
    self.timer_id = None

    # Titlu principal
    title_label = tk.Label(
        root,
        text='🎛️ Consola de Mixaj Audio',
        font=('Arial', 14, 'bold'),
        bg='#2b2b2b',
        fg='#ffffff',
    )
    title_label.pack(pady=15)

    # --- Contor de timp ---
    self.time_label = tk.Label(
        root,
        text='⏱️ 00:00',
        font=('Courier', 16, 'bold'),
        bg='#2b2b2b',
        fg='#4CAF50',
    )
    self.time_label.pack(pady=5)

    # --- Piesa 1 Control ---
    frame1 = tk.Frame(root, bg='#2b2b2b')
    frame1.pack(pady=5, fill='x', padx=30)

    btn_browse1 = tk.Button(
        frame1,
        text='📁 Alege Piesa 1',
        command=self.load_track1,
        bg='#3c3f41',
        fg='white',
        relief='flat',
    )
    btn_browse1.pack(side='left', padx=5)

    self.lbl_path1 = tk.Label(
        frame1,
        text='Niciun fisier',
        fg='#aaaaaa',
        bg='#2b2b2b',
        font=('Arial', 9),
        anchor='w',
    )
    self.lbl_path1.pack(side='left', fill='x', expand=True, padx=5)

    self.slider1 = tk.Scale(
        root,
        from_=0,
        to=100,
        orient='horizontal',
        command=self.update_vol1,
        bg='#3c3f41',
        fg='#ffffff',
        highlightbackground='#2b2b2b',
        troughcolor='#555555',
    )
    self.slider1.set(50)
    self.slider1.pack(fill='x', padx=30, pady=5)

    # --- Piesa 2 Control ---
    frame2 = tk.Frame(root, bg='#2b2b2b')
    frame2.pack(pady=5, fill='x', padx=30)

    btn_browse2 = tk.Button(
        frame2,
        text='📁 Alege Piesa 2',
        command=self.load_track2,
        bg='#3c3f41',
        fg='white',
        relief='flat',
    )
    btn_browse2.pack(side='left', padx=5)

    self.lbl_path2 = tk.Label(
        frame2,
        text='Niciun fisier',
        fg='#aaaaaa',
        bg='#2b2b2b',
        font=('Arial', 9),
        anchor='w',
    )
    self.lbl_path2.pack(side='left', fill='x', expand=True, padx=5)

    self.slider2 = tk.Scale(
        root,
        from_=0,
        to=100,
        orient='horizontal',
        command=self.update_vol2,
        bg='#3c3f41',
        fg='#ffffff',
        highlightbackground='#2b2b2b',
        troughcolor='#555555',
    )
    self.slider2.set(50)
    self.slider2.pack(fill='x', padx=30, pady=5)

    # --- Butoane de Redare ---
    btn_frame = tk.Frame(root, bg='#2b2b2b')
    btn_frame.pack(pady=20)

    self.play_btn = tk.Button(
        btn_frame,
        text='▶ Play Piste',
        command=self.toggle_play,
        bg='#4CAF50',
        fg='white',
        font=('Arial', 10, 'bold'),
        width=12,
        relief='flat',
    )
    self.play_btn.pack(side='left', padx=10)

    stop_btn = tk.Button(
        btn_frame,
        text='⏹ Stop',
        command=self.stop_audio,
        bg='#f44336',
        fg='white',
        font=('Arial', 10, 'bold'),
        width=12,
        relief='flat',
    )
    stop_btn.pack(side='left', padx=10)

  def load_track1(self):
    file_path = filedialog.askopenfilename(
        title='Selecteaza Piesa 1',
        filetypes=[('Fisiere Audio', '*.mp3 *.wav *.ogg')],
    )
    if file_path:
      self.track1 = pygame.mixer.Sound(file_path)
      filename = file_path.split('/')[-1].split('\\')[-1]
      self.lbl_path1.config(text=filename, fg='#4CAF50')
      self.track1.set_volume(self.slider1.get() / 100.0)

  def load_track2(self):
    file_path = filedialog.askopenfilename(
        title='Selecteaza Piesa 2',
        filetypes=[('Fisiere Audio', '*.mp3 *.wav *.ogg')],
    )
    if file_path:
      self.track2 = pygame.mixer.Sound(file_path)
      filename = file_path.split('/')[-1].split('\\')[-1]
      self.lbl_path2.config(text=filename, fg='#4CAF50')
      self.track2.set_volume(self.slider2.get() / 100.0)

  def update_vol1(self, val):
    if self.track1:
      self.track1.set_volume(int(val) / 100.0)

  def update_vol2(self, val):
    if self.track2:
      self.track2.set_volume(int(val) / 100.0)

  def toggle_play(self):
    if not self.track1 or not self.track2:
      messagebox.showwarning(
          'Atentie', 'Te rog sa alegi ambele piese inainte de a da Play!'
      )
      return

    if not self.is_playing:
      self.track1.play(loops=-1)
      self.track2.play(loops=-1)
      self.is_playing = True
      self.start_time = time.time() - getattr(self, 'elapsed_paused', 0)
      self.play_btn.config(text='⏸ Pauza', bg='#ff9800')
      self.update_timer()
    else:
      pygame.mixer.pause()
      self.is_playing = False
      if self.timer_id:
        self.root.after_cancel(self.timer_id)
      self.elapsed_paused = time.time() - self.start_time
      self.play_btn.config(text='▶ Ruleaza', bg='#4CAF50')

  def update_timer(self):
    if self.is_playing:
      elapsed = int(time.time() - self.start_time)
      mins = elapsed // 60
      secs = elapsed % 60
      self.time_label.config(text=f'⏱️ {mins:02d}:{secs:02d}')
      self.timer_id = self.root.after(1000, self.update_timer)

  def stop_audio(self):
    pygame.mixer.stop()
    self.is_playing = False
    if self.timer_id:
      self.root.after_cancel(self.timer_id)
    self.elapsed_paused = 0
    self.time_label.config(text='⏱️ 00:00')
    self.play_btn.config(text='▶ Play Piste', bg='#4CAF50')


if __name__ == '__main__':
  root = tk.Tk()
  app = AudioMixerApp(root)
  root.mainloop()