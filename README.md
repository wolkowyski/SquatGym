# SquatGym 

Sistema web para gestión de gimnasio.

**[▶ Probar el prototipo](https://wolkowyski.github.io/SquatGym/)** (GitHub Pages)

## Ingreso al sistema

Abrir el archivo:

```bash
index.html
```

## Usuarios de prueba
todos los usuarios en minusculas

| Rol | Usuario | Contraseña |
|------|----------|-------------|
| Profesor | profesor | 12345678 |
| Secretaria | secretaria | 12345678 |
| Administrador | administrador | 12345678 |
| Encargado | encargado | 12345678 |

## Cambios en este fork

Este repositorio es un fork del [prototipo original del grupo](https://github.com/badercain2/SquatGym). Respecto de él:

- **Enlaces corregidos:** había 35 enlaces que llevaban a páginas inexistentes:
  - "Cerrar sesión" desde las páginas de segundo nivel;
  - "Notificaciones" desde varias secciones;
  - el logo del panel del administrador y del de notificaciones del profesor, que llevaban al panel de otro rol.
- **Foto del administrador:** el perfil mostraba una foto que no existe en `assets/img`. Ahora arranca sin foto, con el botón para subirla.
- **Chequeo en CI:** [`herramientas/verificar_enlaces.py`](herramientas/verificar_enlaces.py) revisa en cada push que todos los `href`, los `src` y las redirecciones por JavaScript apunten a un archivo que existe, respetando mayúsculas (GitHub Pages las distingue).
