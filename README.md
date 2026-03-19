# Python Network Scanner

A **multithreaded network scanner written in Python** capable of discovering active hosts, open ports and running services in a network.

This tool performs **host discovery, port scanning, banner grabbing and HTTP server detection** to help understand basic network enumeration techniques used in cybersecurity.

---

# 🇧🇷 Português

## Descrição

Este projeto é um **scanner de rede desenvolvido em Python** capaz de identificar:

* Hosts ativos na rede
* Portas abertas
* Serviços em execução
* Informações de banner de serviços
* Servidores HTTP

O scanner utiliza **multithreading** para tornar a varredura muito mais rápida.

Este projeto foi desenvolvido **para fins educacionais e estudo de segurança da informação**.

---

## Funcionalidades

* Ping sweep para descoberta de hosts ativos
* Suporte para:

  * endereço IP
  * rede CIDR (ex: `192.168.1.0/24`)
  * hostname (ex: `google.com`)
* Port scanning TCP
* Banner grabbing
* Detecção de servidor HTTP
* Multithreading com `ThreadPoolExecutor`
* Resumo final do scan

---

## Tecnologias utilizadas

* Python
* Socket Programming
* ThreadPoolExecutor
* ipaddress
* OS commands

---

## Como usar

### 1️⃣ Clone o repositório

```
git clone https://github.com/Khenxz/python-network-scanner.git
```

### 2️⃣ Entre na pasta do projeto

```
cd python-network-scanner
```

### 3️⃣ Execute o scanner

```
python scanner.py
```

### 4️⃣ Digite o alvo da varredura

Você pode inserir:

Rede CIDR

```
192.168.1.0/24
```

Endereço IP

```
192.168.1.1
```

Hostname

```
google.com
```

---

## Exemplo de execução

```
Enter the network address: 192.168.1.0/24

Starting scan on network: 192.168.1.0/24

192.168.1.1 is up.
192.168.1.1 -> Port 80 open (http)
192.168.1.1 -> Port 22 open (ssh)

Scan completed.

Hosts discovered: 1
Open ports found: 2
```

---

# 🇺🇸 English

## Description

This project is a **Python-based network scanner** capable of identifying:

* Active hosts
* Open ports
* Running services
* Service banners
* HTTP servers

The scanner uses **multithreading** to speed up the scanning process.

This project was created **for educational purposes and cybersecurity learning**.

---

## Features

* Ping sweep for host discovery
* Support for:

  * IP addresses
  * CIDR networks (`192.168.1.0/24`)
  * hostnames (`google.com`)
* TCP port scanning
* Banner grabbing
* HTTP server detection
* Multithreading using `ThreadPoolExecutor`
* Scan summary

---

## Example

```
Enter the network address: google.com

Resolved google.com -> 142.250.219.206

Starting scan on network: google.com

142.250.219.206 is up
142.250.219.206 -> Port 80 open (http)
142.250.219.206 -> Port 443 open (https)

Scan completed
```

---

## Disclaimer

This tool was developed **for educational purposes only**.

Do not use this tool against networks or systems **without proper authorization**.
