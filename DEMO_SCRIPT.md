# Guion para Demo DevOps con IA (15 minutos)

## Estado Inicial
✅ Aplicación Python Flask básica con API REST
✅ Tests unitarios con pytest
✅ README con documentación básica

## Script paso a paso para la grabación

### 1. Introducción (2 minutos)
**TÚ DICES**: "Tengo aquí una aplicación Python sencilla. Es una API REST para gestionar tareas, pero le falta toda la parte de DevOps. Vamos a ver cómo la IA me puede ayudar a implementar un pipeline completo."

**MOSTRAR**: Estructura actual del proyecto, ejecutar la app brevemente

---

### 2. Contenedorización (3 minutos)

**PROMPT 1**: 
```
Necesito contenedorizar esta aplicación Flask con Docker. Crea un Dockerfile optimizado para producción y un docker-compose.yml para desarrollo.
```

**PROMPT 2**: 
```
Crea también un .dockerignore para optimizar el build de la imagen.
```

**TÚ DICES**: "Perfecto, ahora tengo mi aplicación containerizada. Veamos si funciona."

**DEMOSTRAR**: `docker-compose up` y probar la aplicación

---

### 3. Pipeline CI/CD (4 minutos)

**PROMPT 3**:
```
Necesito un pipeline de CI/CD con GitHub Actions que incluya:
- Ejecutar tests
- Build de Docker image  
- Deploy automático
- Análisis de código
Crea el archivo .github/workflows/ci-cd.yml
```

**PROMPT 4**:
```
Añade también un workflow para security scanning de la imagen Docker y análisis de dependencias.
```

**TÚ DICES**: "Genial, ahora tengo CI/CD completo con testing automático y análisis de seguridad."

---

### 4. Monitoreo y Observabilidad (3 minutos)

**PROMPT 5**:
```
Añade logging estructurado a la aplicación Flask y métricas básicas para monitoreo. También crea un endpoint /metrics para Prometheus.
```

**PROMPT 6**:
```
Crea un docker-compose.monitoring.yml que incluya Prometheus y Grafana para monitorear la aplicación.
```

**TÚ DICES**: "Ahora tengo observabilidad completa de mi aplicación."

---

### 5. Infrastructure as Code (2 minutos)

**PROMPT 7**:
```
Crea archivos de Terraform para desplegar esta aplicación en AWS ECS con ALB, incluyendo el RDS para base de datos.
```

**TÚ DICES**: "Y con esto tengo infraestructura como código para desplegar en AWS."

---

### 6. Configuración Avanzada (1 minuto)

**PROMPT 8**:
```
Crea archivos de configuración para diferentes entornos (dev, staging, prod) y actualiza la aplicación para usar variables de entorno.
```

**TÜ DICES**: "Perfecto, gestión de configuración por entornos."

---

## Conclusión
**TÚ DICES**: "En menos de 15 minutos, con ayuda de IA, hemos transformado una aplicación Python básica en un proyecto con:
- ✅ Contenedorización completa
- ✅ Pipeline CI/CD automatizado  
- ✅ Análisis de seguridad
- ✅ Monitoreo y observabilidad
- ✅ Infrastructure as Code
- ✅ Gestión de configuración

Esto nos habría tomado horas o días hacerlo manualmente. La IA acelera enormemente las tareas de DevOps."

---

## Notas para la grabación:
- Ten VSCode abierto con el proyecto
- Asegúrate de tener Docker instalado y funcionando  
- Prepara una terminal para demostrar los comandos
- Puedes pausar entre prompts para explicar lo que está generando la IA
- Si algo no funciona perfectamente, es normal, muestra cómo iterar con la IA para mejorarlo