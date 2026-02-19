"""
video_download.py - Descarga de videos de YouTube con progreso e historial
"""
from pytube import YouTube
import os
import threading

class DescargadorYouTube:
    def __init__(self, url, destino, on_progreso=None, on_completado=None, formato='mp4'):
        self.url = url
        self.destino = destino
        self.on_progreso = on_progreso
        self.on_completado = on_completado
        self.formato = formato
        self._yt = None

    def descargar(self):
        thread = threading.Thread(target=self._descargar_video)
        thread.start()

    def _descargar_video(self):
        try:
            self._yt = YouTube(self.url, on_progress_callback=self._progreso)
            if self.formato == "audio mp3":
                stream = self._yt.streams.filter(only_audio=True).first()
            else:
                stream = self._yt.streams.filter(file_extension=self.formato).get_highest_resolution()
            if not stream:
                raise Exception(f"No hay stream disponible para el formato {self.formato}")
            archivo = stream.download(output_path=self.destino)
            if self.formato == "audio mp3":
                # Convertir a mp3 si es necesario
                base, _ = os.path.splitext(archivo)
                mp3_path = base + ".mp3"
                try:
                    import moviepy.editor as mp
                    clip = mp.AudioFileClip(archivo)
                    clip.write_audiofile(mp3_path)
                    os.remove(archivo)
                    archivo = mp3_path
                except Exception:
                    pass  # Si no hay moviepy, dejar el archivo original
            if self.on_completado:
                self.on_completado(archivo)
        except Exception as e:
            if self.on_completado:
                self.on_completado(f"Error: {str(e)}")

    def _progreso(self, stream, chunk, bytes_restantes):
        total = stream.filesize
        descargado = total - bytes_restantes
        porcentaje = int(descargado * 100 / total)
        if self.on_progreso:
            self.on_progreso(porcentaje)
