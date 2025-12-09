# my_project

Bu proje ROS 2 Humble tabanlı, Docker içinde çalıştırılacak üç düğümlü bir demo uygulamadır.

Klasör yapısı:

```
project_root/
├── Dockerfile
├── entrypoint.sh
├── launch/
│   └── my_project.launch.py
├── src/
│   ├── sensor_publisher_pkg/
│   ├── data_processor_pkg/
│   └── command_server_pkg/
├── SSF_HASH.txt
└── README.md
```

Kullanım (host'ta Docker kurulu olmalı):

1) İmaj oluşturma:

```powershell
cd C:\Users\Administrator\PycharmProjects\PythonProject\yeni
docker build -t myrosapp .
```

2) Konteyner çalıştırma:

```powershell
docker run --rm --name myrosapp_run myrosapp
```

3) Alternatif: arka planda çalıştırıp bağlanma:

```powershell
docker run -d --rm --name myrosapp_bg myrosapp
docker ps
docker exec -it myrosapp_bg bash
```

Doğrulama (konteyner içinde):

```bash
ros2 topic list
ros2 topic echo /processed_value
ros2 service call /compute_command "input: 12.5"
```

Notlar:
- `ComputeCommand.srv` servis tanımı `src/command_server_pkg/srv/ComputeCommand.srv` içinde yer alır.
- Eğer build sırasında eksik bağımlılıklar olursa, Dockerfile içeriğini güncelleyip tekrar build yapılmalıdır.

