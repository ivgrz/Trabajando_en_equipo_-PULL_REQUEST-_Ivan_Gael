class Tarea:
	def __init__(self, fecha, hora, descripcion, estado=False):
		self.fecha = fecha
		self.hora = hora
		self.descripcion = descripcion
		self.estado = estado

### Cambio gael, comentario ISSUE

	def __str__(self):
		return (f"Tarea: {self.descripcion}\n"
				f"Fecha: {self.fecha}\n"
				f"Hora: {self.hora}\n"
				f"Estado: {'Completada' if self.estado else 'Pendiente'}")


