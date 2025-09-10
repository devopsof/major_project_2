# Self-Healing Infrastructure Project

## Objective
Auto-detect service failures and recover them using Prometheus, Alertmanager, and Ansible.

## Tools
Prometheus, Alertmanager, Ansible, Flask (Webhook), Nginx, Node Exporter, Ubuntu/Docker

## Workflow
1. Prometheus monitors Nginx & Node Exporter.  
2. Alert fires if Nginx is down.  
3. Alertmanager sends webhook.  
4. Webhook triggers Ansible playbook.  
5. Ansible restarts Nginx automatically.  

## Deliverables
- prometheus.yml (Prometheus config)  
- alert_rules.yml (Alert rules)  
- alertmanager.yml (Webhook receiver)  
- webhook.py (Flask app to call Ansible)  
- restart_nginx.yml (Ansible playbook)  

## Demo
Stopping Nginx triggers alert → webhook → Ansible → Nginx restarts.  
Logs confirm auto-healing.  

## Notes
- Node Exporter: port 9100  
- Nginx: port 80  
- Webhook: port 5001  
