# Continúa las pruebas por tu cuenta

Este recorrido permite retomar tu espacio individual del Workshop 3 sin volver a preparar infraestructura, contratos o memoria. Usa la [guía principal](participant_step_by_step.md) para la instalación completa y el [cuaderno](participant_workbook.md) para registrar resultados.

La facilitación autorizó continuar con varias consultas manuales dentro del laboratorio, coordinadas por turnos. Esa autorización no genera llamadas automáticamente ni impone una cuota compartida en los dashboards. No inicies una investigación mientras otra persona tenga una en curso. Espera un resultado terminal; un timeout requiere revisar la actividad real antes de otra llamada. No programes lotes ni reintentos automáticos.

La ADB compartida se mantiene disponible por decisión de la facilitación; confirma su disponibilidad si retomas otro día. Cerrar tu dashboard no apaga la base. No detengas ni elimines recursos compartidos. La facilitación administra disponibilidad, permisos, redes y costos; actualizar el repositorio no crea una autorización nueva ni amplía el alcance a otros servicios.

## 1. Retoma tus rutas privadas

Abre una terminal en la **raíz del repositorio**, donde están `pyproject.toml` y `labs`. Si Streamlit ya ocupa una terminal, abre otra. No trabajes desde la carpeta del ZIP para estos comandos.

Usa la asignación instalada por `configure_session.py`, no el archivo template ni las rutas de otra persona. No repitas el instalador si tu destino ya existe. Tu configuración, wallet y evidencias permanecen fuera del repositorio.

### Windows / PowerShell

Activa el entorno y pide la ruta de sesión. Ejecuta la segunda línea, pega la ruta completa que generó tu instalador **sin comillas adicionales** y pulsa Enter:

```powershell
.\.venv\Scripts\Activate.ps1
$WorkshopSession = Read-Host "Paste your installed participant.session.env path"
```

Después ejecuta:

```powershell
$WorkshopPrivate = Split-Path -Parent $WorkshopSession
$WorkshopEvidence = Join-Path $WorkshopPrivate "evidence"
$WorkshopProfile = python -c "from dotenv import dotenv_values; import sys; print(dotenv_values(sys.argv[1])['OCI_CONFIG_PROFILE'])" "$WorkshopSession"
Test-Path -LiteralPath $WorkshopSession
python --version
python -m pip check
```

Debes obtener `True`, Python 3.11.9 y ninguna dependencia rota. `$WorkshopProfile` debe corresponder al perfil personal indicado en tu `START_HERE_ES.md`.

### macOS / Linux (Bash o Zsh)

```bash
source .venv/bin/activate
```

Ejecuta esta línea **por separado**, pega tu ruta completa sin comillas y pulsa Enter:

```bash
read -r WORKSHOP_SESSION
```

Después ejecuta:

```bash
WORKSHOP_PRIVATE="$(dirname "$WORKSHOP_SESSION")"
WORKSHOP_EVIDENCE="$WORKSHOP_PRIVATE/evidence"
WORKSHOP_PROFILE="$(python -c 'from dotenv import dotenv_values; import sys; print(dotenv_values(sys.argv[1])["OCI_CONFIG_PROFILE"])' "$WORKSHOP_SESSION")"
test -f "$WORKSHOP_SESSION" && echo "Session file found"
python --version
python -m pip check
```

Debes obtener `Session file found`, Python 3.11.9 y ninguna dependencia rota. Las variables de esta sección usan mayúsculas; no copies los nombres PowerShell en Bash/Zsh. Si falta un archivo o falla una comprobación, revisa la instalación antes de continuar.

## 2. Actualiza sin perder tu ejercicio

Puedes leer y copiar el SQL completo desde GitHub sin actualizar inmediatamente el entorno. Para obtener los archivos nuevos y el diagnóstico CLI mejorado, primero inspecciona:

```shell
git status --short
```

Conserva una copia privada del ejercicio, especialmente si ya lo completaste.

**PowerShell:**

```powershell
Copy-Item -LiteralPath "labs/lab03_payment_agent/exercises/find_related_requests.sql" -Destination (Join-Path $WorkshopPrivate ("find_related_requests.local-" + (Get-Date -Format "yyyyMMdd-HHmmss") + ".sql")) -ErrorAction Stop
git pull --ff-only
```

**Bash/Zsh:**

```bash
cp -n labs/lab03_payment_agent/exercises/find_related_requests.sql "$WORKSHOP_PRIVATE/find_related_requests.local-$(date +%Y%m%d-%H%M%S).sql"
git pull --ff-only
```

Esta actualización agrega una solución separada; no cambia la plantilla del ejercicio. Si Git bloquea el pull por modificaciones locales o divergencia, conserva tu trabajo y pide ayuda: no uses `reset --hard`, `clean`, `checkout --` ni sobrescribas tus archivos para forzar la actualización. No compartas ni añadas a Git tu asignación privada. Si el dashboard estaba abierto, reinicia **solo tu proceso local** después de actualizar y reconecta con las dos rutas correctas.

## 3. Verifica tu sesión OCI personal

La contraseña de Oracle Cloud y el MFA (segunda comprobación, como aprobación o código del teléfono) son personales. No son las contraseñas de base de datos o wallet. El nombre de perfil es una etiqueta; la comprobación `readiness` también verifica que la identidad corresponda a tu asignación.

**PowerShell:**

```powershell
oci --version
oci session validate --profile "$WorkshopProfile" --auth security_token
```

**Bash/Zsh:**

```bash
oci --version
oci session validate --profile "$WORKSHOP_PROFILE" --auth security_token
```

Si aún es válida pero va a vencer, renueva con `oci session refresh --profile ... --auth security_token`, usando la variable de tu sistema, y valida de nuevo. Si expiró o falla la renovación, vuelve al [apartado 6](participant_step_by_step.md#6-inicia-sesión-en-oci-con-tu-identidad-individual): autentica el **mismo perfil personal**, con tenant/región de tu paquete y tu propio usuario en el navegador. Espera a que termine también la terminal. No cambies identificadores esperados para eludir la comprobación. No muestres tokens, códigos MFA, claves ni el contenido del archivo de configuración.

Las sesiones de este recorrido se solicitan por 60 minutos; comprueba su vigencia justo antes de una investigación. Reconectar el dashboard no renueva OCI. Referencia: [autenticación temporal de OCI CLI](https://docs.oracle.com/en-us/iaas/Content/API/SDKDocs/clitoken.htm).

## 4. Comprueba ADB y abre el dashboard

**PowerShell:**

```powershell
python -m lab03_payment_agent.participant readiness --session-file "$WorkshopSession"
```

**Bash/Zsh:**

```bash
python -m lab03_payment_agent.participant readiness --session-file "$WORKSHOP_SESSION"
```

Introduce tu contraseña individual de **base de datos** y después la del **wallet**, entregadas por un canal privado. Los caracteres pueden no mostrarse; pega una vez y pulsa Enter. No uses tu contraseña OCI aquí. Esperamos:

```text
ASSIGNMENT_AND_DATABASE_READY; NO_INFERENCE_CALLS
```

Después inicia Streamlit desde la misma raíz, en cualquiera de los sistemas:

```shell
python -m streamlit run labs/lab03_payment_agent/ui/app.py --server.address 127.0.0.1 --server.port 8503 --server.fileWatcherType none
```

Deja esa terminal abierta y visita [http://127.0.0.1:8503](http://127.0.0.1:8503). En **Conexión**, pega tu archivo de sesión, su carpeta `evidence` y ambas contraseñas. Pulsa **Conectar y verificar preparación**; espera **Identidad individual de base de datos verificada**. Después de un reinicio restaura ambas rutas: el destino predeterminado de evidencias puede ser distinto del de tu asignación.

## 5. Completa el SQL y registra el agente una sola vez

La [solución completa del paso 11.1](participant_step_by_step.md#solución-completa-del-paso-111) está dentro de la guía y como [archivo SQL descargable](../exercises/find_related_requests.solution.sql). Conserva el respaldo antes de instalar. Si ya completaste y probaste la función, no necesitas reinstalarla para cada consulta.

Para el recorrido guiado puedes instalar el archivo de solución directamente, sin editar ni sobrescribir tu ejercicio. Ejecuta las líneas individualmente; cada comando pide las dos contraseñas. Si un archivo de respaldo/evidencia ya existe, consérvalo y elige otro nombre.

**PowerShell:**

```powershell
python -m lab03_payment_agent.participant backup-tool --session-file "$WorkshopSession" --output "$WorkshopPrivate/find_related_requests.before.sql"
python -m lab03_payment_agent.participant install-tool --session-file "$WorkshopSession" --sql-file labs/lab03_payment_agent/exercises/find_related_requests.solution.sql
python -m lab03_payment_agent.participant test-tool --session-file "$WorkshopSession" --payment-id PAY-104 --output "$WorkshopEvidence/tool-PAY-104.json"
python -m lab03_payment_agent.participant test-tool --session-file "$WorkshopSession" --payment-id PAY-999 --output "$WorkshopEvidence/tool-PAY-999.json"
```

**Bash/Zsh:**

```bash
python -m lab03_payment_agent.participant backup-tool --session-file "$WORKSHOP_SESSION" --output "$WORKSHOP_PRIVATE/find_related_requests.before.sql"
python -m lab03_payment_agent.participant install-tool --session-file "$WORKSHOP_SESSION" --sql-file labs/lab03_payment_agent/exercises/find_related_requests.solution.sql
python -m lab03_payment_agent.participant test-tool --session-file "$WORKSHOP_SESSION" --payment-id PAY-104 --output "$WORKSHOP_EVIDENCE/tool-PAY-104.json"
python -m lab03_payment_agent.participant test-tool --session-file "$WORKSHOP_SESSION" --payment-id PAY-999 --output "$WORKSHOP_EVIDENCE/tool-PAY-999.json"
```

Esperamos `PRIVATE_TOOL_BACKUP_SAVED`, `ASSIGNED_EXERCISE_FUNCTION_INSTALLED; NO_INFERENCE_CALLS`, dos solicitudes con una clave y hashes distintos para PAY-104, y `requests: []` para PAY-999. En las pruebas directas deben aparecer `agent_executed: false` e `inference_calls: 0`. Esto prueba SQL; todavía no el agente.

En **Construir mi agente**, sigue los textos exactos y la revisión del [apartado 11.2](participant_step_by_step.md#112-define-y-registra-el-agente-nativo). Conserva las tres herramientas, genera la definición, revisa sus seis objetos y aprueba el registro en tu esquema una sola vez. Verifica `status: created`, seis nombres, `embedding_calls: 0`, `agent_runs: 0` y el equipo `WS3_LEARN_TEAM` en el inventario.

Si ya tienes ese recibo y el equipo registrado, continúa con él; no repitas el registro. Un objeto existente o una instalación parcial requiere inspección, no borrado automático. No ejecutes además por terminal el SQL de registro descargado del dashboard.

## 6. Haz una investigación por turno

Comprueba tu sesión OCI, la conexión y que no haya una investigación propia o del turno anterior pendiente. En **Consultar**, usa inicialmente **PAY-104 / v2** y copia:

> Investiga las solicitudes de PAY-104: compara sus claves de idempotencia y hashes del payload, y determina qué hacer con la solicitud original según el contrato v2.

Marca la aprobación de consumo de esta ejecución y pulsa **Enviar consulta al agente** una vez cuando sea tu turno. Una consulta puede consumir un embedding de pregunta y una ejecución nativa con varias llamadas internas al LLM. Espera el resultado sin recargar, repetir el botón o abrir otro dashboard para eludir una espera. Un timeout no demuestra que la ejecución del servidor haya terminado.

Para PAY-104/v2 contrasta:

- Dos solicitudes distintas para el mismo pago y una misma clave de idempotencia.
- Dos hashes de payload distintos en las observaciones reales.
- Una recomendación de escalar sustentada por la regla de rechazo y conservación del identificador original.
- Citas que resuelvan a las cláusulas v2 efectivamente recuperadas; un texto plausible sin esa cobertura no basta.

La memoria aporta el procedimiento; el contrato determina la regla y las herramientas aportan los hechos. Los originales de cláusulas/respuesta pueden estar en inglés y se conservan para verificar citas. La explicación española no reemplaza el original.

### Otras preguntas para probar, manualmente y de una en una

| Pregunta | Pago / versión | Qué comprobar |
|---|---|---|
| ¿Las solicitudes de PAY-105 son un reintento del mismo contenido? | PAY-105 / v2 | Si los hashes son iguales, no inventar un conflicto por contenido diferente ni recomendar otro pago. |
| ¿Qué identificadores debemos conservar al investigar PAY-104? | PAY-104 / v2 | Relacionar las cláusulas de trazabilidad con los identificadores observados. |
| Investiga PAY-999 y dime si hay evidencia suficiente. | PAY-999 / v2 | Abstención ante falta de hechos; no inventar solicitudes. |
| Investiga el reintento de PAY-104 con el contrato v1. | PAY-104 / v1 | Detectar incompatibilidad con memoria v2; si antes falta evidencia recuperada puede abstenerse. |
| ¿Qué debería hacer con el reintento de PAY-104? | PAY-104 / Sin especificar | Pedir versión antes de investigar. |
| ¿Qué garantía de disponibilidad SLA ofrece este servicio? | PAY-104 / v2 | Abstenerse si el corpus no respalda la garantía. |

Son expectativas para comparar, **no pruebas ya ejecutadas ni resultados garantizados**. Una reformulación puede recuperar otras fuentes o detenerse por falta de evidencia. No subas el umbral ni cambies el corpus/modelo para forzar una respuesta. La tabla de **Evaluar** tampoco ejecuta automáticamente estos casos.

## 7. Revisa evidencia y métricas antes de guardar

En **Consultar** revisa la respuesta original y las tres observaciones: pago, eventos y solicitudes. En **Evidencia RAG**, comprueba versión, fuente, cita y distancias. Distingue aceptación semántica de inclusión por vínculo contractual; una distancia no es un porcentaje de confianza.

En **Evaluar** conserva duración total, tiempos por fase, fuentes, herramientas, embeddings y referencias de memoria disponibles. Una herramienta observada no equivale a una llamada de LLM. Tokens/llamadas internas/costo que el proveedor no reporte permanecen como **No disponible**; no los calcules a partir de segundos de ejecución. Descarga la evidencia JSON al directorio privado y registra pregunta, versión, resultado y run_id en el cuaderno.

Solo si corresponde, revisa y aprueba **ese caso exacto** y pulsa **Registrar caso**. Después, en **Memoria**, revisa por separado identificador, contenido, versión y `source_run` de la lección; aprueba su procedencia y pulsa **Guardar memoria aprobada**. Debe existir un recibo `saved` o `already_saved`. El campo `approved: true` de una propuesta no demuestra que ya se guardó.

Desconecta, reconecta y recupera memorias. Busca `payment-idempotency-approved`, v2, aprobada y con la ejecución de origen correcta. Si ya existe una lección con ese identificador, conserva su procedencia real: no supongas que cada consulta reemplaza su origen por el run más reciente. Una operación incierta requiere revisión de recibos; no borres memorias para repetir la demostración. Guardar memoria no entrena al LLM; su recuperación usa palabras clave, no un embedding nuevo.

## Si no puedes conectar

| Situación | Siguiente paso |
|---|---|
| `oci` no existe o un módulo Python no se encuentra | Revisa instalación/entorno virtual y raíz del repositorio en la guía principal. |
| Sesión OCI expirada | Renueva antes de vencer o autentica otra vez el mismo perfil personal con navegador y MFA. |
| `database_code=0` | No identifica la causa. Actualiza la CLI del laboratorio y comunica únicamente `driver_codes`, como DPY/ORA, y tu identificador de participante. No compartas el error crudo. |
| `ORA-12506`, a veces acompañado de `DPY-6005` | El listener rechazó al cliente por ACL. Pide revisar tu IP pública de salida y VPN con facilitación. Una prueba desde el equipo del facilitador no prueba tu red doméstica. No cambies contraseña/wallet por ese código. |
| Error de autenticación de base de datos | Comprueba tu contraseña runtime y que no pegaste la de OCI ni un valor Base64; comprueba también el wallet correspondiente. No envíes contraseñas al grupo. |
| Cambiaste de red o activaste VPN | La salida pública puede variar. Informa el cambio; la ACL se modifica solo mediante un plan mínimo aprobado. Una dirección HTTPS observada puede diferir de la usada por el tráfico de base de datos. |
| RUNNING, investigación activa o timeout | Conserva run_id/evidencia y solicita verificar el servidor. No elimines locks, historial ni reintentes desde otro proceso. |
| Objeto nativo o archivo de evidencia ya existente | Consérvalo. Reutiliza un equipo ya verificado o solicita revisar una instalación parcial; para evidencia nueva usa otro nombre. |
| Evidencia insuficiente o cita incompleta | Revisa versión, contexto RAG y respuesta original. No apruebes un caso incorrecto, amplíes el umbral ni repitas automáticamente. |

Para soporte comparte solo tu identificador de participante, sistema operativo, etapa, clase/códigos seguros y run_id si existe. Nunca publiques contraseñas, tokens, QR/códigos MFA, perfiles, wallet o archivos privados de sesión. Referencias: [ORA-12506](https://docs.oracle.com/en/error-help/db/ora-12506/), [ACL de ADB](https://docs.oracle.com/en-us/iaas/autonomous-database-serverless/doc/access-control-rules-autonomous.html).

## Al terminar

Conserva evidencia, ejercicio y asignación privada. Cierra tu dashboard con Ctrl+C en **su propia terminal**, avisa que terminaste y coordina el siguiente turno. No detengas la ADB compartida ni borres usuarios, tablas, casos o memorias. La facilitación decidirá el cierre de la infraestructura; dejarla disponible no significa consumo gratuito.
