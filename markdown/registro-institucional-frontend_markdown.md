**Smartlend - Frontend handoff** 

Registro institucional 

## **Registro institucional mediante codigo de acceso** 

Guia corta para implementar el nuevo registro manual en frontend. No reemplaza login, prestamos, bodeguero ni registro facial. 

## **Endpoint nuevo** 

## **`POST ${API_BASE_URL}/usuarios/api/registro-institucional/`** 

**Autenticacion:** no requiere token. **Content-Type:** application/json. 

La regla importante: el frontend envia **`codigo_acceso`** ; el backend asigna el rol internamente y no confia en **`id_rol`** . 

## **1. Flujo esperado en la pantalla** 

|**Paso**|**Frontend**|**Backend**|
|---|---|---|
|1|Usuario abre registro manual.|No participa aun.|
|2|Usuario escribe sus datos y el**`codigo_acceso`**.|No se valida seguridad solo por frontend.|
|3|Opcional: mostrar campos segun el codigo escrito.|El servidor es la fuente de verdad.|
|4|Enviar POST sin token y sin**`id_rol`**.|Convierte codigo a rol y crea el usuario.|
|5|Mostrar exito o error.|Devuelve 201 o 400.|



## **2. Codigos y comportamiento** 

|**Codigo**|**Rol asignado**|**Regla frontend**|
|---|---|---|
|**`027072003`**|Estudiante|Debe pedir y enviar**`id_carrera`**.|
|**`015072003`**|Docente|No requiere**`id_carrera`**en el backend actual.|
|Cualquier otro|Ninguno|Mostrar error: codigo invalido o expirado.|
|**Nota de seguridad**<br>El frontend puede usar estos codigos para cambiar la UI, pero no debe tratarlos como seguridad real. El backend<br>vuelve a validar el codigo y decide el rol final.|||



## **3. Body JSON** 

|**Campo**|**Tipo**|**Requerido**|**Notas**|
|---|---|---|---|
|rut|string|Si|Debe ser unico.|
|nombres|string|Si|Nombre del usuario.|



Documento generado desde backend. El servidor siempre decide el rol final. 

Pagina 1 

**Smartlend - Frontend handoff** 

Registro institucional 

|**Campo**|**Tipo**|**Requerido**|**Notas**|
|---|---|---|---|
|apellidos|string|Si|Apellidos del usuario.|
|correo|email|Si|Debe ser unico.|
|password|string|Si|Se guarda hasheada.|
|codigo_acceso|string|Si|Decide si sera Estudiante o Docente.|
|id_carrera|number|Solo Estudiante|Usar ID real de carrera.|
|id_rol|number|No|No enviarlo. Si llega, backend lo ignora.|



## **4. Ejemplos de request** 

## **Registro de Estudiante:** 

```
POST /usuarios/api/registro-institucional/
Content-Type: application/json
```

```
{
  "rut": "12345678-9",
  "nombres": "Ada",
  "apellidos": "Lovelace",
  "correo": "ada@example.com",
  "password": "clave-segura-123",
  "id_carrera": 1,
  "codigo_acceso": "027072003"
}
```

## **Registro de Docente:** 

```
POST /usuarios/api/registro-institucional/
Content-Type: application/json
```

```
{
  "rut": "87654321-0",
  "nombres": "Grace",
  "apellidos": "Hopper",
  "correo": "grace@example.com",
  "password": "clave-segura-123",
  "codigo_acceso": "015072003"
}
```

## **5. Respuestas** 

|**Caso**|**HTTP**|**Respuesta**|`,`<br>`l."`|
|---|---|---|---|
|Exito|201|`{`<br>`"mensaje": "Usuario registrado exitosamente como Estudiante"`<br>`"user_id": 123`<br>`}`||
|Codigo invalido|400|`{`<br>`"error": "Codigo de acceso invalido o expirado."`<br>`}`||
|Falta carrera para<br>Estudiante|400|`{`<br>`"error": "El campo id_carrera es obligatorio para este perfi`<br>`}`||



Otros errores propios del serializer pueden venir por campo, por ejemplo **`correo`** o **`rut`** duplicado. 

## **6. Ejemplo fetch** 

Documento generado desde backend. El servidor siempre decide el rol final. 

Pagina 2 

**Smartlend - Frontend handoff** 

Registro institucional 

```
async function registrarInstitucional(form) {
  const response = await fetch(
    `${API_BASE_URL}/usuarios/api/registro-institucional/`,
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        rut: form.rut,
        nombres: form.nombres,
        apellidos: form.apellidos,
        correo: form.correo,
        password: form.password,
        id_carrera: form.idCarrera || undefined,
        codigo_acceso: form.codigoAcceso.trim()
      })
    }
  );
  const data = await response.json();
  if (!response.ok) {
    throw data;
  }
  return data;
}
```

## **7. Checklist frontend** 

|**OK**|**Tarea**|
|---|---|
|[ ]|Crear pantalla o modo de registro manual institucional.|
|[ ]|Agregar input obligatorio**`codigo_acceso`**.|
|[ ]|No mostrar ni enviar selector libre de rol en este flujo.|
|[ ]|Si codigo es de Estudiante, pedir**`id_carrera`**.|
|[ ]|Enviar POST sin token y sin**`id_rol`**.|
|[ ]|Mostrar mensaje de exito con**`mensaje`**.|
|[ ]|Mostrar errores 400 usando**`error`**o errores por campo.|
|**Fuera de alcance de este cambio**<br>El endpoint**`/usuarios/auth/register-face/`**sigue con su flujo anterior. Login, prestamos y el alta<br>protegida de bodeguero no cambian.||



Consideracion: si la pantalla publica necesita listar carreras antes de iniciar sesion, verifiquen si el frontend ya tiene esa lista disponible. Si no, puede hacer falta exponer un catalogo publico de carreras. 

Documento generado desde backend. El servidor siempre decide el rol final. 

Pagina 3 

