# Instrucciones para ejecutar mi código

Si quieres usar mi ejercicio de distancia en tu laptop, sigue estos pasos:

### 1. Clonar el repositorio
Entra a la carpeta de código (`src`) de tu workspace de ROS 2 y descarga el proyecto:
```bash
cd ~/nombre_de_tu_workspace/src
git clone [https://github.com/Armevc09/ejercicio_distancia_ws.git](https://github.com/Armevc09/ejercicio_distancia_ws.git)


cd ..
colcon build --packages-select pk1 pk2

### 💡 Cómo guardarlo ahora mismo desde tu terminal:

1. **Entra a la carpeta:** `cd ~/ejercicio_distancia_ws`
2. **Crea/Edita el archivo:** `nano README.md`
3. **Pega el texto de arriba.**
4. **Guarda y sal:** `Ctrl + O`, `Enter`, `Ctrl + X`.
5. **Sube el cambio a GitHub:**
   ```bash
   git add README.md
   git commit -m "Instrucciones de clonación añadidas"
   git push origin main
