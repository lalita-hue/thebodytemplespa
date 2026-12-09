# Proceso de Payroll y Bono de Georgina (instrucciones recibidas el 9 dic 2026)

## Fuentes
- Google Sheet **"Payroll"** (id `15ueU6Vd5ef6S9x3NW6awN-dRo3dxZ9kmnZIb-vzHe1w`).
- GoHighLevel (GHL), location `oz27FgTyetnlFEnG2O11`. Se usa con Claude in Chrome. Las citas se leen del API de la lista de
  citas (`POST backend.leadconnectorhq.com/calendars/events/<location>/search/`), copiando los headers de la propia página
  (Accept, Content-Type, channel, source, version, token-id).
- Los add-ons de cada cita solo salen en el drawer "Booking details" del calendario, o como items extra en la orden
  (`payments/orders/<orderId>`).
- Propinas y cobros en el spa salen de las facturas (`invoices/<id>`): campos `tipsReceived`, `total` e `invoiceItems`.
  Se ligan a la cita por contacto y fecha. A veces paga otra persona: buscar por apellido.
- Nombres de terapeutas: `users/?locationId=...`
- Las horas de GHL vienen en UTC. En octubre EDT = UTC-4; desde el 1 nov EST = UTC-5.

## Staff actual
Julia Miller, Adam Kozachyn, Ann Loyer, Lalita Sundari (dueña), Mabry Cooper, Malynda Barakadyn, Marty Bertoni,
y Georgina Mc Bain (programadora, 0%).

## Cómo armar un ciclo de payroll (2 semanas)
1. Duplicar la pestaña del último ciclo y renombrarla "Cycle <MES> <día> - <MES> <día> <año>". Borrar solo los datos de
   las filas de entradas. Semana 1 empieza en la fila 19 y semana 2 en la 179. Actualizar los títulos de las filas 1, 17
   y 177. Borrar el log de add-ons (fila 334 en adelante). Agregar el nombre del ciclo arriba de la lista "Pay Cycles"
   (columna K de "Matriz (DONT TOUCH)", con Insert > Cells > shift down).
2. Traer las citas del rango desde GHL. Cuentan las que están en el calendario, incluidas las "Confirmed". No cuentan
   no-show, cancelaciones ni citas reagendadas a otro ciclo.
3. Una fila por cita. Columnas: Client | Therapist | Percentage | Day | Date | Service | Service cost | Commission | Tip |
   Net profit | Notes | Review.
   - Percentage, Commission y Net profit son fórmulas. Percentage busca al terapeuta en la Matriz.
     Commission = Percentage × Service cost. Net profit = Service cost − Commission.
   - Service cost = precio de la orden en GHL (lo realmente pagado, con descuentos). Couples massage: precio por persona
     (total ÷ 2), y cada fila lleva su terapeuta.
   - Memberships con precio 0: Lymphatic Package/Membership = $120; Membership 90 Min Deep Recovery = $165.
   - Tip = `tipsReceived` de las facturas. Se divide en partes iguales entre las citas del mismo contacto ese día
     (parejas). Una propina pagada por adelantado para un ciclo futuro va al ciclo de la cita.
   - Add-ons = filas aparte, mismo cliente, terapeuta y fecha, con el add-on en Service. Comisión igual que cualquier fila.
     El texto de Service debe coincidir exacto con el catálogo de la Matriz (columnas E, H e I). Si no existe, usar el
     nombre más parecido, o agregarlo a la columna H (servicios) o I (add-ons).
   - Review = casilla sin marcar (Insert > Checkbox, no el texto "FALSE"). La marca la persona al revisar.
4. Log de add-ons (ADD-ONS / UPGRADES LOG): cada add-on del ciclo en una fila con "Georgina Mc Bain", el add-on, el precio,
   $0.10 de bono, la fecha y la nota "Add-on en reserva GHL (terapeuta)".
5. Para pegar: portapapeles (textarea + copy, haciendo clic en la página antes) y pegar con ctrl+v desde el Name Box.
   Verificar después: que todos los servicios existan en el catálogo; que los totales del resumen (filas 4–14) cuadren;
   que no haya filas con precio vacío.
6. Entregar los totales por terapeuta. Marcar claramente lo no confirmado: citas sin terapeuta, citas futuras dentro del
   ciclo, facturas sin cita, precios supuestos.

## Comisión de Georgina (bono mensual, pestaña "Georgina Bonus")
- Solo cuentan visitas donde "Booked by" = Georgina Mc Bain (API: `createdBy.userId = GsYbT3st89lCZ9br97vA`). Las agendadas
  por Lalita (`l9RzLvtlZA2vYqYLhGIM`) o por el widget online (createdBy nulo, "Booked by -") no cuentan.
- Cada persona = 1 visita; couples massage = 2 visitas. Cuentan las que sí se hicieron (showed y confirmed). No cuentan
  no-show, canceladas ni reagendadas a otro mes.
- Add-ons valen siempre $0.10 para ella, sin importar quién agendó. Cada add-on es una fila aparte. Cuenta todo add-on en el
  calendario o en la orden, con las mismas exclusiones.
- 3 tiers (los asigna la jefa; siempre mostrar los tres totales):
  - Tier 1 (1–19 reservas/mes): $0.50 por reserva, sin requisitos.
  - Tier 2 (20–39): $1.00 por reserva. Requiere Performance Score 85+ y Show-Up Rate 80%+.
  - Tier 3 (40+): $1.50 por reserva. Mismos requisitos que Tier 2.
  - Total por tier = visitas × tarifa + (add-ons × $0.10).
- La pestaña lista cada visita y cada add-on en su fila (cliente, tipo, servicio, terapeuta, fecha, estado en GHL,
  "Count?"); los totales se calculan solos con fórmulas.
- Se arma por mes calendario, no por ciclo. Las citas de otros creadores se revisan solo para confirmar que fueron online
  o de Lalita. Para add-ons de citas que no agendó ella: órdenes/facturas, drawer del calendario o el payroll de cada ciclo.
- Al cerrar el mes: redactar un correo en inglés a Lalita ("Good morning Ms. Lalita,") con el resumen y la tabla de los
  3 tiers, pidiendo que avise qué tier aplica. Corto.

## Reglas generales
- Antes de empezar, decir qué se entendió. Solo hacer preguntas que cambien el resultado. Si algo es ambiguo o no se puede
  confirmar, decirlo en vez de adivinar.
- Guardar toda la información recibida.
