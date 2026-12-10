# Calendario Mobile Appuntamenti (Odoo 18)

Addon personalizzato per il modulo Calendar di Odoo Community 18.

## Funzionalità

- Form appuntamento mobile con cliente/partecipanti, telefono, indirizzo, note, stato, responsabile e luogo.
- Campo HTML `preview_html` sanitizzato, disponibile via API e modificabile nel form.
- Campo incluso nella vista calendario per mostrarlo nel dettaglio/anteprima dell'evento, anche nella finestra di sola lettura aperta toccando l'appuntamento da telefono.
- Anteprima HTML ridotta nella card del calendario.

## Installazione sul server indicato

Il percorso addons personalizzati configurato è `/opt/odoo18/addons_custom` e il servizio systemd è `odoo18`.

Copiare la cartella `custom_calendar_mobile` in `/opt/odoo18/addons_custom/`, assicurarsi che proprietario e gruppo siano `odoo18`, poi riavviare il servizio:

```bash
sudo chown -R odoo18:odoo18 /opt/odoo18/addons_custom/custom_calendar_mobile
sudo systemctl restart odoo18
```

In Odoo, aggiornare l'elenco delle applicazioni e installare il modulo. Per modifiche successive, usare **Aggiorna/Upgrade** sul modulo.

## Campo per integrazioni

Nome tecnico: `preview_html` (tipo HTML). Esempio di contenuto:

```html
<strong>Cliente VIP</strong><br/>Chiamare prima dell'appuntamento
```

Il campo `fields.Html` usa la sanitizzazione standard di Odoo; non inviare script o HTML non fidato. Non è stato testato qui il collegamento con la piattaforma esterna: va verificato usando l'API/metodo di integrazione che quella piattaforma supporta.
