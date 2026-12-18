# Лабораторна 2 — журнал команд (варіант 3, префікс andrii)

Команди виконано на хості Windows 11 (Docker Desktop). Нижче — реальний вивід.


### 3.1 Підготовка середовища


## `docker --version`

```
Docker version 29.10.2, build 57d3ebd
```


## `docker info`

```
Client: Docker Engine - Community
 Version:    29.10.2
 Context:    desktop-linux
 Debug Mode: false
 Plugins:
  agent: Docker AI Agent Runner (Docker Inc.)
    Version:  v1.170.1
    Path:     C:\Program Files\Docker\cli-plugins\docker-agent.exe
  ai: Docker AI Agent - Ask Gordon (Docker Inc.)
    Version:  v1.34.0
    Path:     C:\Program Files\Docker\cli-plugins\docker-ai.exe
  buildx: Docker Buildx (Docker Inc.)
    Version:  v0.39.0
    Path:     C:\Program Files\Docker\cli-plugins\docker-buildx.exe
  compose: Docker Compose (Docker Inc.)
    Version:  v5.8.1
    Path:     C:\Program Files\Docker\cli-plugins\docker-compose.exe
  debug: Get a shell into any image or container (Docker Inc.)
    Version:  0.49.0
    Path:     C:\Program Files\Docker\cli-plugins\docker-debug.exe
  desktop: Docker Desktop commands (Docker Inc.)
    Version:  4.103.0
    Path:     C:\Program Files\Docker\cli-plugins\docker-desktop.exe
  dhi: CLI for managing Docker Hardened Images (Docker Inc.)
    Version:  v1.0.0
    Path:     C:\Program Files\Docker\cli-plugins\docker-dhi.exe
  extension: Manages Docker extensions (Docker Inc.)
    Version:  v0.2.32
    Path:     C:\Program Files\Docker\cli-plugins\docker-extension.exe
  init: Creates Docker-related starter files for your project (Docker Inc.)
    Version:  v1.4.1
    Path:     C:\Program Files\Docker\cli-plugins\docker-init.exe
  mcp: Docker MCP Plugin (Docker Inc.)
    Version:  v0.44.3
    Path:     C:\Program Files\Docker\cli-plugins\docker-mcp.exe
  model: Docker Model Runner (Docker Inc.)
    Version:  v1.2.11
    Path:     C:\Program Files\Docker\cli-plugins\docker-model.exe
  offload: Docker Offload (Docker Inc.)
    Version:  v0.8.10
    Path:     C:\Program Files\Docker\cli-plugins\docker-offload.exe
  pass: Docker Pass Secrets Manager Plugin (beta) (Docker Inc.)
    Version:  v0.4.2
    Path:     C:\Program Files\Docker\cli-plugins\docker-pass.exe
  sandbox: "docker sandbox" is deprecated, use Docker Sandboxes instead (Docker Inc.)
    Version:  v0.13.0
    Path:     C:\Program Files\Docker\cli-plugins\docker-sandbox.exe
  scout: Docker Scout (Docker Inc.)
    Version:  v1.28.0
    Path:     C:\Program Files\Docker\cli-plugins\docker-scout.exe

Server:
 Containers: 0
  Running: 0
  Paused: 0
  Stopped: 0
 Images: 0
 Server Version: 29.10.2
 Storage Driver: overlayfs
  driver-type: io.containerd.snapshotter.v1
 Logging Driver: local
 Cgroup Driver: cgroupfs
 Cgroup Version: 2
 Plugins:
  Volume: local
  Network: bridge host ipvlan macvlan null overlay
  Log: awslogs fluentd gcplogs gelf journald json-file local splunk syslog
 CDI spec directories:
  /etc/cdi
  /run/cdi
 Discovered Devices:
  cdi: docker.com/gpu=webgpu
  cdi: nvidia.com/gpu=all
 Swarm: inactive
 Runtimes: io.containerd.runc.v2 nvidia runc
 Default Runtime: runc
 Init Binary: docker-init
 containerd version: b7a25261e029d68978bbf290df0a62fc819b3c51
 runc version: v1.5.3-0-g46365c62
 init version: de40ad0
 Security Options:
  seccomp
   Profile: builtin
  cgroupns
 Kernel Version: 6.18.58.1-microsoft-standard-WSL2
 Operating System: Docker Desktop
 OSType: linux
 Architecture: x86_64
 CPUs: 12
 Total Memory: 15.58GiB
 Name: docker-desktop
 ID: 37a3f252-7109-416b-b64f-5bf491fc79ed
 Docker Root Dir: /var/lib/docker
 Debug Mode: false
 HTTP Proxy: http.docker.internal:3128
 HTTPS Proxy: http.docker.internal:3128
 No Proxy: hubproxy.docker.internal
 Labels:
  com.docker.desktop.address=npipe://\\.\pipe\docker_cli
 Experimental: false
 Insecure Registries:
  hubproxy.docker.internal:5555
  127.0.0.0/8
  ::1/128
 Live Restore Enabled: false
 Firewall Backend: iptables
```


### 3.2 Вебсервер


## `docker run -d -p 8080:80 --name andrii-webserver caddy:2.11`

```
c79ba442927a893f80a0fc986e1743807fb19963bfd8f94d8685e39bf5812dd4
Unable to find image 'caddy:2.11' locally
2.11: Pulling from library/caddy
4f4fb700ef54: Pulling fs layer
e3a802d3a0a9: Pulling fs layer
881fc932939e: Pulling fs layer
c4d6974dbf71: Pulling fs layer
5000c332a1cc: Pulling fs layer
4f4fb700ef54: Download complete
e3a802d3a0a9: Download complete
c4d6974dbf71: Download complete
881fc932939e: Download complete
ed4aeb1ef3c3: Download complete
881fc932939e: Pull complete
e3a802d3a0a9: Pull complete
c4d6974dbf71: Pull complete
f4183d0ed1bf: Download complete
5000c332a1cc: Download complete
5000c332a1cc: Pull complete
4f4fb700ef54: Pull complete
Digest: sha256:ba5419d52b77fc3e52d78418342ed27f009d9d36dbae790d12a5dfbbde1b4ab7
Status: Downloaded newer image for caddy:2.11
```


## `docker ps`

```
CONTAINER ID   IMAGE        COMMAND                  CREATED         STATUS         PORTS                                     NAMES
c79ba442927a   caddy:2.11   "caddy run --config …"   4 seconds ago   Up 3 seconds   0.0.0.0:8080->80/tcp, [::]:8080->80/tcp   andrii-webserver
```


## `curl -i http://localhost:8080`

```
HTTP/1.1 200 OK
Accept-Ranges: bytes
Content-Length: 18753
Content-Type: text/html; charset=utf-8
Etag: "dmnj3yzylon4-egx"
Last-Modified: Thu, 05 Nov 2026 19:37:07 GMT
Server: Caddy
Vary: Accept-Encoding
Date: Fri, 18 Dec 2026 19:36:09 GMT

<!DOCTYPE html>
<html>
<head>
	<title>Caddy works!</title>
	<meta charset="utf-8">
	<meta name="viewport" content="width=device-width, initial-scale=1.0">
	<link rel="icon" href="data:,">
	<style>
		* {
			box-sizing: border-box;
			padding: 0;
			margin: 0;
		}

		body {
			background: #f1f4f5;
			font-family: Inter, sans-serif;
			font-size: 20px;
			-webkit-font-smoothing: antialiased;
		}

		a {
			color: #2f79ff;
			text-decoration: none;
		}

		a:hover {
			text-decoration: underline;
		}

		.stack {
			width: 70%;
			max-width: 1150px;
			margin: 25px 0 150px 25px;
			display: flex;
			align-content: flex-start;
		}

		.paper {
			position: relative;
			flex-shrink: 0;
			width: 100%;

			background: white;
			border-radius: 3px;
			box-shadow: 1px 2px 4px 1px rgba(0, 0, 0, .15);
			padding: 100px;
		}

		#paper1 {
			top: 45px;
			left: 50px;
		}

		#paper2 {
			top: 20px;
			left: -100%;
		}

		#paper3 {
			top: 25px;
			transform: rotate(-4deg);
			left: -200%;
		}

		#caddy {
			max-width: 300px;
			margin-bottom: 50px;
		}

		#caddy .caddy-color {
			fill: #005e7e;
		}

		h1 {
			font-size: 20px;
			margin-bottom: 50px;
		}

		h1 .emoji {
			font-size: 150%;
			vertical-align: middle;
		}

		h1 .lang {
			margin-right: 1.25em;
		}

		h2 {
			font-size: 28px;
			margin-top: 1.5em;
		}

		p,
		ol,
		ul {
			color: #333;
			line-height: 1.5em;
		}

		p {
			margin: 1.5em 0;
		}

		ol,
		ul {
			margin: .5em 0 .5em 2em;
		}

		ol li,
		ul li {
			margin-left: 1em;
			margin-bottom: .5em;
		}

		li ol {
			list-style-type: lower-alpha;
		}

		code {
			color: #000;
			font-family: Menlo, monospace;
			background: #f0f0f0;
			border-radius: 2px;
			padding: 4px 8px;
			font-size: 90%;
		}

		.warn {
			color: #dd0000;
		}

		footer {
			color: #777;
			font-size: 16px;
			text-align: center;
			max-width: 600px;
			margin: 0 auto 50px;
		}

		#disclaimer {
			font-size: 14px;
			margin-top: 20px;
			display: inline-block;
			border-top: 1px solid #ccc;
			padding: 20px;
		}

		@media (max-width: 1100px) {
			.stack {
				width: 85%;
			}
		}

		@media (max-width: 800px) {
			.stack {
				margin: 0 0 50px 0;
				width: 100%;
			}

			.paper {
				padding: 50px;
			}

			#paper1,
			#paper2 {
				display: none;
			}

			#paper3 {
				left: 0;
				transform: none;
				top: 0;
			}

			#caddy {
				max-width: 300px;
				margin-bottom: 45px;
				display: block;
			}
		}
	</style>
</head>

<body>
	<div class="stack">
		<div class="paper" id="paper1"></div>
		<div class="paper" id="paper2"></div>
		<div class="paper" id="paper3">
			<a href="https://caddyserver.com/" title="Caddy Web Server">
				<svg id="caddy" viewBox="0 0 379 114" version="1.1" xmlns="http://www.w3.org/2000/svg"
					xmlns:xlink="http://www.w3.org/1999/xlink" xml:space="preserve" xmlns:serif="http://www.serif.com/"
					style="fill-rule:evenodd;clip-rule:evenodd;stroke-linecap:round;stroke-linejoin:round;">
					<g transform="matrix(1,0,0,1,-35.5985,-67.948)">
						<g transform="matrix(1.16548,0,0,1.10195,-124,-68.27)">
							<g id="Light-Logo" serif:id="Light Logo"
								transform="matrix(0.858013,0,0,0.907485,-3243.42,-1469.17)">
								<g id="Logo" transform="matrix(1,0,0,1,21.4759,36.7359)">
									<g id="Icon">
										<g>
											<g
												transform="matrix(-0.191794,-0.715786,0.715786,-0.191794,4329.14,4673.64)">
												<path
													d="M3901.56,610.734C3893.53,610.261 3886.06,608.1 3879.2,604.877C3872.24,601.608 3866.04,597.093 3860.8,591.633C3858.71,589.457 3856.76,587.149 3854.97,584.709C3853.2,582.281 3851.57,579.733 3850.13,577.066C3845.89,569.224 3843.21,560.381 3842.89,550.868C3842.57,543.321 3843.64,536.055 3845.94,529.307C3848.37,522.203 3852.08,515.696 3856.83,510.049L3855.79,509.095C3850.39,514.54 3846.02,520.981 3842.9,528.125C3839.84,535.125 3838.03,542.781 3837.68,550.868C3837.34,561.391 3839.51,571.425 3843.79,580.306C3845.27,583.38 3847.03,586.304 3849.01,589.049C3851.01,591.806 3853.24,594.39 3855.69,596.742C3861.75,602.568 3869,607.19 3877.03,610.1C3884.66,612.867 3892.96,614.059 3901.56,613.552L3901.56,610.734Z"
													style="fill:rgb(31,136,192);" />
											</g>
											<g
												transform="matrix(-0.191794,-0.715786,0.715786,-0.191794,4329.14,4673.64)">
												<path
													d="M3875.69,496.573C3879.62,494.538 3883.8,492.897 3888.2,491.786C3892.49,490.704 3896.96,490.124 3901.56,490.032C3903.82,490.13 3906.03,490.332 3908.21,490.688C3917.13,492.147 3925.19,495.814 3932.31,500.683C3936.13,503.294 3939.59,506.335 3942.81,509.619C3947.09,513.98 3950.89,518.816 3953.85,524.232C3958.2,532.197 3960.96,541.186 3961.32,550.868C3961.61,558.748 3960.46,566.345 3957.88,573.322C3956.09,578.169 3953.7,582.753 3950.66,586.838C3947.22,591.461 3942.96,595.427 3938.27,598.769C3933.66,602.055 3928.53,604.619 3923.09,606.478C3922.37,606.721 3921.6,606.805 3920.93,607.167C3920.42,607.448 3920.14,607.854 3919.69,608.224L3920.37,610.389C3920.98,610.432 3921.47,610.573 3922.07,610.474C3922.86,610.344 3923.55,609.883 3924.28,609.566C3931.99,606.216 3938.82,601.355 3944.57,595.428C3947.02,592.903 3949.25,590.174 3951.31,587.319C3953.59,584.168 3955.66,580.853 3957.43,577.348C3961.47,569.34 3964.01,560.422 3964.36,550.868C3964.74,540.511 3962.66,530.628 3958.48,521.868C3955.57,515.775 3951.72,510.163 3946.95,505.478C3943.37,501.962 3939.26,498.99 3934.84,496.562C3926.88,492.192 3917.87,489.76 3908.37,489.229C3906.12,489.104 3903.86,489.054 3901.56,489.154C3896.87,489.06 3892.3,489.519 3887.89,490.397C3883.3,491.309 3878.89,492.683 3874.71,494.525L3875.69,496.573Z"
													style="fill:rgb(31,136,192);" />
											</g>
										</g>
										<g>
											<g transform="matrix(-3.37109,-0.514565,0.514565,-3.37109,4078.07,1806.88)">
												<path
													d="M22,12C22,10.903 21.097,10 20,10C19.421,10 18.897,10.251 18.53,10.649C18.202,11.006 18,11.481 18,12C18,13.097 18.903,14 20,14C21.097,14 22,13.097 22,12Z"
													style="fill:none;fill-rule:nonzero;stroke:rgb(31,136,192);stroke-width:1.05px;" />
											</g>
											<g transform="matrix(-5.33921,-5.26159,-3.12106,-6.96393,4073.87,1861.55)">
												<path
													d="M10.315,5.333C10.315,5.333 9.748,5.921 9.03,6.673C7.768,7.995 6.054,9.805 6.054,9.805L6.237,9.86C6.237,9.86 8.045,8.077 9.36,6.771C10.107,6.028 10.689,5.444 10.689,5.444L10.315,5.333Z"
													style="fill:rgb(31,136,192);" />
											</g>
										</g>
										<g id="Padlock" transform="matrix(3.11426,0,0,3.11426,3938.31,1737.25)">
											<g>
												<path
													d="M9.876,21L18.162,21C18.625,21 19,20.625 19,20.162L19,11.838C19,11.375 18.625,11 18.162,11L5.838,11C5.375,11 5,11.375 5,11.838L5,16.758"
													style="fill:none;stroke:rgb(34,182,56);stroke-width:1.89px;stroke-linecap:butt;stroke-linejoin:miter;" />
												<path d="M8,11L8,7C8,4.806 9.806,3 12,3C14.194,3 16,4.806 16,7L16,11"
													style="fill:none;fill-rule:nonzero;stroke:rgb(34,182,56);stroke-width:1.89px;" />
											</g>
										</g>
										<g>
											<g transform="matrix(5.30977,0.697415,-0.697415,5.30977,3852.72,1727.97)">
												<path
													d="M22,12C22,11.659 21.913,11.337 21.76,11.055C21.421,10.429 20.756,10 20,10C18.903,10 18,10.903 18,12C18,13.097 18.903,14 20,14C21.097,14 22,13.097 22,12Z"
													style="fill:none;fill-rule:nonzero;stroke:rgb(31,136,192);stroke-width:0.98px;" />
											</g>
											<g transform="matrix(4.93114,2.49604,1.11018,5.44847,3921.41,1726.72)">
												<path
													d="M8.902,6.77C8.902,6.77 7.235,8.253 6.027,9.366C5.343,9.996 4.819,10.502 4.819,10.502L5.52,11.164C5.52,11.164 6.021,10.637 6.646,9.951C7.749,8.739 9.219,7.068 9.219,7.068L8.902,6.77Z"
													style="fill:rgb(31,136,192);" />
											</g>
										</g>
									</g>
									<g id="Wordmark" transform="matrix(1.54159,0,0,2.8744,2710.6,709.804)">
										<g id="y" transform="matrix(0.50291,0,0,0.281607,905.533,304.987)">
											<path
												d="M192.152,286.875L202.629,268.64C187.804,270.106 183.397,265.779 180.143,263.391C176.888,261.004 174.362,257.99 172.563,254.347C170.765,250.705 169.866,246.691 169.866,242.305L169.866,208.107L183.21,208.107L183.21,242.213C183.21,245.188 183.896,247.822 185.268,250.116C186.64,252.41 188.465,254.197 190.743,255.475C193.022,256.754 195.501,257.393 198.182,257.393C200.894,257.393 203.393,256.75 205.68,255.463C207.966,254.177 209.799,252.391 211.178,250.105C212.558,247.818 213.248,245.188 213.248,242.213L213.248,208.107L226.545,208.107L226.545,242.305C226.545,246.707 225.378,258.46 218.079,268.64C215.735,271.909 207.835,286.875 207.835,286.875L192.152,286.875Z"
												style="fill:rgb(47,47,47);fill-rule:nonzero;" />
										</g>
										<g id="add" transform="matrix(0.525075,0,0,0.281607,801.871,304.987)">
											<g transform="matrix(116.242,0,0,116.242,161.846,267.39)">
												<path
													d="M0.276,0.012C0.227,0.012 0.186,0 0.15,-0.024C0.115,-0.048 0.088,-0.08 0.069,-0.12C0.05,-0.161 0.04,-0.205 0.04,-0.254C0.04,-0.305 0.051,-0.35 0.072,-0.39C0.094,-0.431 0.125,-0.463 0.165,-0.487C0.205,-0.51 0.254,-0.522 0.31,-0.522C0.366,-0.522 0.413,-0.51 0.452,-0.486C0.491,-0.463 0.521,-0.431 0.542,-0.39C0.562,-0.35 0.573,-0.305 0.573,-0.256L0.573,-0L0.458,-0L0.458,-0.095L0.456,-0.095C0.446,-0.076 0.433,-0.058 0.417,-0.042C0.401,-0.026 0.381,-0.013 0.358,-0.003C0.335,0.007 0.307,0.012 0.276,0.012ZM0.307,-0.086C0.337,-0.086 0.363,-0.093 0.386,-0.108C0.408,-0.123 0.426,-0.144 0.438,-0.17C0.45,-0.195 0.456,-0.224 0.456,-0.256C0.456,-0.288 0.45,-0.317 0.438,-0.342C0.426,-0.367 0.409,-0.387 0.387,-0.402C0.365,-0.417 0.338,-0.424 0.308,-0.424C0.276,-0.424 0.249,-0.417 0.226,-0.402C0.204,-0.387 0.186,-0.366 0.174,-0.341C0.162,-0.315 0.156,-0.287 0.156,-0.255C0.156,-0.224 0.162,-0.195 0.174,-0.169C0.186,-0.144 0.203,-0.123 0.226,-0.108C0.248,-0.093 0.275,-0.086 0.307,-0.086Z"
													style="fill:rgb(47,47,47);fill-rule:nonzero;" />
											</g>
											<g transform="matrix(116.242,0,0,116.242,226.592,267.39)">
												<path
													d="M0.306,0.012C0.265,0.012 0.229,0.006 0.196,-0.008C0.163,-0.021 0.135,-0.039 0.112,-0.064C0.089,-0.088 0.071,-0.117 0.059,-0.151C0.046,-0.185 0.04,-0.222 0.04,-0.263C0.04,-0.315 0.051,-0.36 0.072,-0.399C0.093,-0.437 0.122,-0.468 0.159,-0.489C0.196,-0.511 0.239,-0.522 0.287,-0.522C0.311,-0.522 0.333,-0.518 0.355,-0.511C0.377,-0.504 0.396,-0.493 0.413,-0.48C0.431,-0.466 0.445,-0.451 0.455,-0.433L0.456,-0.433L0.456,-0.73L0.571,-0.73L0.571,-0.261C0.571,-0.205 0.56,-0.156 0.537,-0.115C0.515,-0.074 0.484,-0.043 0.444,-0.021C0.405,0.001 0.358,0.012 0.306,0.012ZM0.306,-0.086C0.335,-0.086 0.361,-0.093 0.384,-0.107C0.406,-0.122 0.423,-0.141 0.436,-0.167C0.448,-0.192 0.455,-0.221 0.455,-0.255C0.455,-0.288 0.448,-0.317 0.436,-0.343C0.423,-0.368 0.406,-0.388 0.383,-0.402C0.361,-0.417 0.335,-0.424 0.305,-0.424C0.276,-0.424 0.251,-0.417 0.228,-0.402C0.206,-0.387 0.188,-0.368 0.175,-0.342C0.163,-0.317 0.156,-0.288 0.156,-0.255C0.156,-0.222 0.163,-0.193 0.175,-0.167C0.188,-0.142 0.206,-0.122 0.229,-0.108C0.251,-0.093 0.277,-0.086 0.306,-0.086Z"
													style="fill:rgb(47,47,47);fill-rule:nonzero;" />
											</g>
											<g transform="matrix(116.242,0,0,116.242,290.293,267.39)">
												<path
													d="M0.306,0.012C0.265,0.012 0.229,0.006 0.196,-0.008C0.163,-0.021 0.135,-0.039 0.112,-0.064C0.089,-0.088 0.071,-0.117 0.059,-0.151C0.046,-0.185 0.04,-0.222 0.04,-0.263C0.04,-0.315 0.051,-0.36 0.072,-0.399C0.093,-0.437 0.122,-0.468 0.159,-0.489C0.196,-0.511 0.239,-0.522 0.287,-0.522C0.311,-0.522 0.333,-0.518 0.355,-0.511C0.377,-0.504 0.396,-0.493 0.413,-0.48C0.431,-0.466 0.445,-0.451 0.455,-0.433L0.456,-0.433L0.456,-0.73L0.571,-0.73L0.571,-0.261C0.571,-0.205 0.56,-0.156 0.537,-0.115C0.515,-0.074 0.484,-0.043 0.444,-0.021C0.405,0.001 0.358,0.012 0.306,0.012ZM0.306,-0.086C0.335,-0.086 0.361,-0.093 0.384,-0.107C0.406,-0.122 0.423,-0.141 0.436,-0.167C0.448,-0.192 0.455,-0.221 0.455,-0.255C0.455,-0.288 0.448,-0.317 0.436,-0.343C0.423,-0.368 0.406,-0.388 0.383,-0.402C0.361,-0.417 0.335,-0.424 0.305,-0.424C0.276,-0.424 0.251,-0.417 0.228,-0.402C0.206,-0.387 0.188,-0.368 0.175,-0.342C0.163,-0.317 0.156,-0.288 0.156,-0.255C0.156,-0.222 0.163,-0.193 0.175,-0.167C0.188,-0.142 0.206,-0.122 0.229,-0.108C0.251,-0.093 0.277,-0.086 0.306,-0.086Z"
													style="fill:rgb(47,47,47);fill-rule:nonzero;" />
											</g>
										</g>
										<g id="c"
											transform="matrix(-0.0716462,0.31304,-0.583685,-0.0384251,1489.76,-444.051)">
											<path
												d="M2668.11,700.4C2666.79,703.699 2666.12,707.216 2666.12,710.766C2666.12,726.268 2678.71,738.854 2694.21,738.854C2709.71,738.854 2722.3,726.268 2722.3,710.766C2722.3,704.111 2719.93,697.672 2715.63,692.597L2707.63,699.378C2710.33,702.559 2711.57,706.602 2711.81,710.766C2712.2,717.38 2706.61,724.52 2697.27,726.637C2683.9,728.581 2676.61,720.482 2676.61,710.766C2676.61,708.541 2677.03,706.336 2677.85,704.269L2668.11,700.4Z"
												style="fill:rgb(46,46,46);" />
										</g>
									</g>
								</g>
								<g id="R" transform="matrix(0.497016,0,0,0.497016,2390.38,823.152)">
									<g transform="matrix(1,0,0,1,-0.10786,0.450801)">
										<g transform="matrix(12.1247,0,0,12.1247,3862.61,1929.9)">
											<path
												d="M0.073,-0L0.073,-0.7L0.383,-0.7C0.428,-0.7 0.469,-0.69 0.506,-0.67C0.543,-0.651 0.572,-0.623 0.594,-0.588C0.616,-0.553 0.627,-0.512 0.627,-0.465C0.627,-0.418 0.615,-0.377 0.592,-0.342C0.569,-0.306 0.539,-0.279 0.501,-0.259L0.57,-0.128C0.574,-0.12 0.579,-0.115 0.584,-0.111C0.59,-0.107 0.596,-0.106 0.605,-0.106L0.664,-0.106L0.664,-0L0.587,-0C0.56,-0 0.535,-0.007 0.514,-0.02C0.493,-0.034 0.476,-0.052 0.463,-0.075L0.381,-0.232C0.375,-0.231 0.368,-0.231 0.361,-0.231C0.354,-0.231 0.347,-0.231 0.34,-0.231L0.192,-0.231L0.192,-0L0.073,-0ZM0.192,-0.336L0.368,-0.336C0.394,-0.336 0.417,-0.341 0.438,-0.351C0.459,-0.361 0.476,-0.376 0.489,-0.396C0.501,-0.415 0.507,-0.438 0.507,-0.465C0.507,-0.492 0.501,-0.516 0.488,-0.535C0.475,-0.554 0.459,-0.569 0.438,-0.579C0.417,-0.59 0.394,-0.595 0.369,-0.595L0.192,-0.595L0.192,-0.336Z"
												style="fill:rgb(46,46,46);fill-rule:nonzero;" />
										</g>
									</g>
									<g transform="matrix(1,0,0,1,0.278569,0.101881)">
										<circle cx="3866.43" cy="1926.14" r="8.923"
											style="fill:none;stroke:rgb(46,46,46);stroke-width:2px;stroke-linecap:butt;stroke-linejoin:miter;" />
									</g>
								</g>
							</g>
						</g>
					</g>
				</svg>
			</a>

			<h1>
				<!-- English --> <span class="lang">Congratulations!</span>
				<!-- Japanese --> <span class="lang">おめでとう!</span>
				<!-- Spanish --> <span class="lang">¡Felicidades!</span>
				<!-- Chinese --> <span class="lang">恭喜!</span>
				<!-- Hindi --> <span class="lang">बधाई हो!</span>
				<!-- Russian --> <span class="lang">Поздравляю!</span>
				<!-- Ukrainian --> <span class="lang">Вітаю!</span>
				<!-- Dutch --> <span class="lang">Gefeliciteerd!</span>
				<!-- German --> <span class="lang">Glückwunsch!</span>
				<span class="emoji">🎊</span>
			</h1>

			<p>
				Your web server is working. Now make it work for you. 💪
			</p>
			<p>
				Caddy is ready to serve your site over HTTPS:
			</p>
			<ol>
				<li>Point your domain's A/AAAA DNS records at this machine.</li>
				<li>Upload your site's files to <code>/var/www/html</code>.
				<li>
					Edit your Caddyfile at <code>/etc/caddy/Caddyfile</code>:
					<ol>
						<li>Replace <code>:80</code> with your domain name</li>
						<li>Change the site root to <code>/var/www/html</code></li>
					</ol>
				</li>
				<li>Reload the configuration: <code>systemctl reload caddy</code></li>
				<li>Visit your site!</li>
			</ol>
			<h2>If that worked 🥳</h2>
			<p>
				Awesome! You won't have to look at this slanted page anymore.
			</p>
			<p>
				Remember, Caddy can do a lot more than serve static files. It's also a powerful reverse proxy and
				application platform. You can use the Caddyfile to enable any other features you need. Or you could use
				Caddy's API to configure it programmatically.
			</p>
			<p>
				Everything you need to know is either in the <a href="https://caddyserver.com/docs/">📖 Caddy
					documentation</a> or the manual for your OS/platform. Have fun!
			</p>

			<h2>If that didn't work 😶</h2>
			<p>
				It's okay, you can fix it! First check the following things:
			</p>
			<ul>
				<li>Service status: <code>systemctl status caddy</code></li>
				<li>Logs: <code>journalctl --no-pager -u caddy</code></li>
				<li>Are your site's files readable by the caddy user and group? <code>ls -la /var/www/html</code></li>
				<li>Is the caddy home directory writeable? <code>ls -la /var/lib/caddy</code></li>
				<li>Ensure your domain's A and/or AAAA records point to your machine's public IP address:
					<code>dig example.com</code></li>
				<li>Are your ports 80 and 443 externally reachable, and is Caddy able to bind to them? Check your
					firewalls, port forwarding, and other network configuration.</li>
			</ul>
			<p>
				<b class="warn">WAIT!</b> Before trying again, switch to <a
					href="https://letsencrypt.org/docs/staging-environment/">Let's Encrypt's staging environment</a> to
				avoid being accidentally <a href="https://letsencrypt.org/docs/rate-limits/">rate limited</a>. Once you
				get everything else working, it's safe to switch back.
			</p>
			<p>
				Depending on your DNS provider, it may take a while for the DNS records to propagate. Even when
				everything is configured properly, automated challenges to obtain TLS certificates usually take several
				seconds, but may take up to several minutes or hours.
			<p>
				If you still need help, we have a <a href="https://caddy.community/">great community</a>! First <a
					href="https://caddy.community/search">try a search</a>, and if your question is original, go ahead
				and ask it! Remember to pay it forward and help others too. 😁
			</p>
			<p>
				Visit Caddy on:
				<b><a href="https://github.com/caddyserver/caddy" title="Caddy on GitHub">GitHub</a></b>
				or
				<b><a href="https://twitter.com/caddyserver" title="@caddyserver on Twitter">Twitter</a></b>
				or
				<b><a href="https://caddy.community/" title="Caddy forums">Our Forum</a></b>
			</p>
		</div>
	</div>

	<footer>
		&copy; Copyright The Caddy Authors

		<div id="disclaimer">
			The Caddy project is not responsible for the content, disposition, or behavior of this Web
			property, which is independently owned and maintained. For inquiries, please contact the site owner or
			hosting provider.
		</div>
	</footer>

</body>

</html>
```


### 3.3 СКБД


## `docker run -d --name andrii-database mongo:8.0`

```
810e955d5b69781b4105dfba85c6d7b7b6f9a612bde61956dc9ba3f4462591d6
Unable to find image 'mongo:8.0' locally
8.0: Pulling from library/mongo
dc9cc0a20ae6: Pulling fs layer
caaf8127b094: Pulling fs layer
e6cd674fe33b: Pulling fs layer
973cd1c1109b: Pulling fs layer
9f9412c33977: Pulling fs layer
15bdf6865e91: Pulling fs layer
a169a61e11c9: Pulling fs layer
ac68e023718a: Pulling fs layer
dc9cc0a20ae6: Download complete
15bdf6865e91: Download complete
e6cd674fe33b: Download complete
9f9412c33977: Download complete
a169a61e11c9: Download complete
ac68e023718a: Download complete
6edf6e83c318: Download complete
c00c32cbbfb2: Download complete
973cd1c1109b: Download complete
9f9412c33977: Pull complete
973cd1c1109b: Pull complete
a169a61e11c9: Pull complete
15bdf6865e91: Pull complete
e6cd674fe33b: Pull complete
ac68e023718a: Pull complete
caaf8127b094: Download complete
dc9cc0a20ae6: Pull complete
caaf8127b094: Pull complete
Digest: sha256:409c6c0c62512e19f2b24460e17d5114ed147d555ef4b782d72c902cb816c81c
Status: Downloaded newer image for mongo:8.0
```


## `docker ps`

```
CONTAINER ID   IMAGE        COMMAND                  CREATED          STATUS          PORTS                                     NAMES
810e955d5b69   mongo:8.0    "docker-entrypoint.s…"   4 seconds ago    Up 3 seconds    27017/tcp                                 andrii-database
c79ba442927a   caddy:2.11   "caddy run --config …"   52 seconds ago   Up 51 seconds   0.0.0.0:8080->80/tcp, [::]:8080->80/tcp   andrii-webserver
```


## `docker logs andrii-database`

```
{"t":{"$date":"2026-12-18T19:36:54.285+00:00"},"s":"I",  "c":"CONTROL",  "id":23285,   "ctx":"main","msg":"Automatically disabling TLS 1.0, to force-enable TLS 1.0 specify --sslDisabledProtocols 'none'"}
{"t":{"$date":"2026-12-18T19:36:54.288+00:00"},"s":"I",  "c":"EXECUTOR", "id":11280000,"ctx":"main","msg":"Starting thread pool","attr":{"poolName":"parallel execution pool","numThreads":0,"minThreads":0,"maxThreads":128}}
{"t":{"$date":"2026-12-18T19:36:54.288+00:00"},"s":"I",  "c":"CONTROL",  "id":5945603, "ctx":"main","msg":"Multi threading initialized"}
{"t":{"$date":"2026-12-18T19:36:54.289+00:00"},"s":"I",  "c":"NETWORK",  "id":4648601, "ctx":"main","msg":"Implicit TCP FastOpen unavailable. If TCP FastOpen is required, set at least one of the related parameters","attr":{"relatedParameters":["tcpFastOpenServer","tcpFastOpenClient","tcpFastOpenQueueSize"]}}
{"t":{"$date":"2026-12-18T19:36:54.289+00:00"},"s":"I",  "c":"EXECUTOR", "id":11280000,"ctx":"main","msg":"Starting thread pool","attr":{"poolName":"AuthorizationManager","numThreads":0,"minThreads":0,"maxThreads":1000000000}}
{"t":{"$date":"2026-12-18T19:36:54.289+00:00"},"s":"I",  "c":"EXECUTOR", "id":11280000,"ctx":"main","msg":"Starting thread pool","attr":{"poolName":"ThreadPool2","numThreads":0,"minThreads":0,"maxThreads":1}}
{"t":{"$date":"2026-12-18T19:36:54.289+00:00"},"s":"I",  "c":"EXECUTOR", "id":11280000,"ctx":"main","msg":"Starting thread pool","attr":{"poolName":"OCSPCache","numThreads":0,"minThreads":0,"maxThreads":8}}
{"t":{"$date":"2026-12-18T19:36:54.289+00:00"},"s":"I",  "c":"NETWORK",  "id":4915701, "ctx":"main","msg":"Initialized wire specification","attr":{"spec":{"incomingExternalClient":{"minWireVersion":0,"maxWireVersion":25},"incomingInternalClient":{"minWireVersion":0,"maxWireVersion":25},"outgoing":{"minWireVersion":6,"maxWireVersion":25},"isInternalClient":true}}}
{"t":{"$date":"2026-12-18T19:36:54.289+00:00"},"s":"I",  "c":"EXECUTOR", "id":11280000,"ctx":"main","msg":"Starting thread pool","attr":{"poolName":"ThreadPool1","numThreads":0,"minThreads":0,"maxThreads":1}}
{"t":{"$date":"2026-12-18T19:36:54.289+00:00"},"s":"I",  "c":"EXECUTOR", "id":11280000,"ctx":"main","msg":"Starting thread pool","attr":{"poolName":"ThreadPool3","numThreads":0,"minThreads":0,"maxThreads":1}}
{"t":{"$date":"2026-12-18T19:36:54.291+00:00"},"s":"I",  "c":"EXECUTOR", "id":11280000,"ctx":"main","msg":"Starting thread pool","attr":{"poolName":"IndexBuildsCoordinatorMongod","numThreads":0,"minThreads":0,"maxThreads":1000000000}}
{"t":{"$date":"2026-12-18T19:36:54.291+00:00"},"s":"I",  "c":"EXECUTOR", "id":11280000,"ctx":"main","msg":"Starting thread pool","attr":{"poolName":"ReadWriteConcernDefaults","numThreads":0,"minThreads":0,"maxThreads":1}}
{"t":{"$date":"2026-12-18T19:36:54.291+00:00"},"s":"I",  "c":"TENANT_M", "id":7091600, "ctx":"main","msg":"Starting TenantMigrationAccessBlockerRegistry"}
{"t":{"$date":"2026-12-18T19:36:54.291+00:00"},"s":"I",  "c":"EXECUTOR", "id":11280000,"ctx":"main","msg":"Starting thread pool","attr":{"poolName":"TenantMigrationBlockerAsyncThreadPool","numThreads":0,"minThreads":0,"maxThreads":4}}
{"t":{"$date":"2026-12-18T19:36:54.291+00:00"},"s":"I",  "c":"CONTROL",  "id":4615611, "ctx":"initandlisten","msg":"MongoDB starting","attr":{"pid":1,"port":27017,"dbPath":"/data/db","architecture":"64-bit","host":"810e955d5b69"}}
{"t":{"$date":"2026-12-18T19:36:54.291+00:00"},"s":"I",  "c":"CONTROL",  "id":23403,   "ctx":"initandlisten","msg":"Build Info","attr":{"buildInfo":{"version":"8.0.40","gitVersion":"64a02417d09c0fed482bc8ac72ac57125884961e","openSSLVersion":"OpenSSL 3.0.13 30 Jan 2024","modules":[],"allocator":"tcmalloc-google","environment":{"distmod":"ubuntu2404","distarch":"x86_64","target_arch":"x86_64"}}}}
{"t":{"$date":"2026-12-18T19:36:54.291+00:00"},"s":"I",  "c":"CONTROL",  "id":51765,   "ctx":"initandlisten","msg":"Operating System","attr":{"os":{"name":"Ubuntu","version":"24.04"}}}
{"t":{"$date":"2026-12-18T19:36:54.291+00:00"},"s":"I",  "c":"CONTROL",  "id":21951,   "ctx":"initandlisten","msg":"Options set by command line","attr":{"options":{"net":{"bindIp":"*"}}}}
{"t":{"$date":"2026-12-18T19:36:54.291+00:00"},"s":"I",  "c":"EXECUTOR", "id":11280000,"ctx":"initandlisten","msg":"Starting thread pool","attr":{"poolName":"OCSPManagerHTTP","numThreads":0,"minThreads":1,"maxThreads":10}}
{"t":{"$date":"2026-12-18T19:36:54.292+00:00"},"s":"W",  "c":"NETWORK",  "id":11621101,"ctx":"initandlisten","msg":"Overriding max connections to honor `capMemoryConsumptionForPreAuthBuffers` settings","attr":{"limit":204211}}
{"t":{"$date":"2026-12-18T19:36:54.293+00:00"},"s":"I",  "c":"STORAGE",  "id":22297,   "ctx":"initandlisten","msg":"Using the XFS filesystem is strongly recommended with the WiredTiger storage engine. See http://dochub.mongodb.org/core/prodnotes-filesystem","tags":["startupWarnings"]}
{"t":{"$date":"2026-12-18T19:36:54.294+00:00"},"s":"I",  "c":"STORAGE",  "id":22315,   "ctx":"initandlisten","msg":"Opening WiredTiger","attr":{"config":"create,cache_size=7465M,session_max=33000,eviction=(threads_min=4,threads_max=4),config_base=false,statistics=(fast),log=(enabled=true,remove=true,path=journal,compressor=snappy),builtin_extension_config=(zstd=(compression_level=6)),file_manager=(close_idle_time=600,close_scan_interval=10,close_handle_minimum=2000),statistics_log=(wait=0),json_output=(error,message),verbose=[recovery_progress:1,checkpoint_progress:1,compact_progress:1,backup:0,checkpoint:0,compact:0,evict:0,history_store:0,recovery:0,rts:0,salvage:0,tiered:0,timestamp:0,transaction:0,verify:0,log:0],prefetch=(available=true,default=false),"}}
{"t":{"$date":"2026-12-18T19:36:54.505+00:00"},"s":"I",  "c":"WTRECOV",  "id":22430,   "ctx":"initandlisten","msg":"WiredTiger message","attr":{"message":{"ts_sec":1797622614,"ts_usec":505399,"thread":"1:0x7e1dcbf89280","session_name":"txn-recover","category":"WT_VERB_RECOVERY_PROGRESS","log_id":1000000,"category_id":34,"verbose_level":"DEBUG_1","verbose_level_id":1,"msg":"recovery log replay has successfully finished and ran for 0 milliseconds"}}}
{"t":{"$date":"2026-12-18T19:36:54.505+00:00"},"s":"I",  "c":"WTRECOV",  "id":22430,   "ctx":"initandlisten","msg":"WiredTiger message","attr":{"message":{"ts_sec":1797622614,"ts_usec":505544,"thread":"1:0x7e1dcbf89280","session_name":"txn-recover","category":"WT_VERB_RECOVERY_PROGRESS","log_id":1000000,"category_id":34,"verbose_level":"DEBUG_1","verbose_level_id":1,"msg":"Set global recovery timestamp: (0, 0)"}}}
{"t":{"$date":"2026-12-18T19:36:54.505+00:00"},"s":"I",  "c":"WTRECOV",  "id":22430,   "ctx":"initandlisten","msg":"WiredTiger message","attr":{"message":{"ts_sec":1797622614,"ts_usec":505570,"thread":"1:0x7e1dcbf89280","session_name":"txn-recover","category":"WT_VERB_RECOVERY_PROGRESS","log_id":1000000,"category_id":34,"verbose_level":"DEBUG_1","verbose_level_id":1,"msg":"Set global oldest timestamp: (0, 0)"}}}
{"t":{"$date":"2026-12-18T19:36:54.505+00:00"},"s":"I",  "c":"WTRECOV",  "id":22430,   "ctx":"initandlisten","msg":"WiredTiger message","attr":{"message":{"ts_sec":1797622614,"ts_usec":505605,"thread":"1:0x7e1dcbf89280","session_name":"txn-recover","category":"WT_VERB_RECOVERY","log_id":1493201,"category_id":33,"verbose_level":"INFO","verbose_level_id":0,"msg":"recovery was completed successfully and took 0ms, including 0ms for the log replay, 0ms for the rollback to stable, and 0ms for the checkpoint."}}}
{"t":{"$date":"2026-12-18T19:36:54.505+00:00"},"s":"I",  "c":"WTRECOV",  "id":22430,   "ctx":"initandlisten","msg":"WiredTiger message","attr":{"message":{"ts_sec":1797622614,"ts_usec":505623,"thread":"1:0x7e1dcbf89280","session_name":"txn-recover","category":"WT_VERB_RECOVERY_PROGRESS","log_id":1493201,"category_id":34,"verbose_level":"INFO","verbose_level_id":0,"msg":"recovery was completed successfully and took 0ms, including 0ms for the log replay, 0ms for the rollback to stable, and 0ms for the checkpoint."}}}
{"t":{"$date":"2026-12-18T19:36:54.531+00:00"},"s":"I",  "c":"STORAGE",  "id":4795906, "ctx":"initandlisten","msg":"WiredTiger opened","attr":{"durationMillis":237}}
{"t":{"$date":"2026-12-18T19:36:54.531+00:00"},"s":"I",  "c":"RECOVERY", "id":23987,   "ctx":"initandlisten","msg":"WiredTiger recoveryTimestamp","attr":{"recoveryTimestamp":{"$timestamp":{"t":0,"i":0}}}}
{"t":{"$date":"2026-12-18T19:36:54.564+00:00"},"s":"I",  "c":"STORAGE",  "id":9529901, "ctx":"initandlisten","msg":"Initializing durable catalog","attr":{"numRecords":0}}
{"t":{"$date":"2026-12-18T19:36:54.564+00:00"},"s":"I",  "c":"STORAGE",  "id":9529902, "ctx":"initandlisten","msg":"Retrieving all idents from storage engine"}
{"t":{"$date":"2026-12-18T19:36:54.564+00:00"},"s":"I",  "c":"STORAGE",  "id":9529903, "ctx":"initandlisten","msg":"Initializing all collections in durable catalog","attr":{"numEntries":0}}
{"t":{"$date":"2026-12-18T19:36:54.577+00:00"},"s":"W",  "c":"CONTROL",  "id":22120,   "ctx":"initandlisten","msg":"Access control is not enabled for the database. Read and write access to data and configuration is unrestricted","tags":["startupWarnings"]}
{"t":{"$date":"2026-12-18T19:36:54.578+00:00"},"s":"W",  "c":"CONTROL",  "id":9068900, "ctx":"initandlisten","msg":"For customers running the current memory allocator, we suggest changing the contents of the following sysfsFile","attr":{"allocator":"tcmalloc-google","sysfsFile":"/sys/kernel/mm/transparent_hugepage/enabled","currentValue":"never","desiredValue":"always"},"tags":["startupWarnings"]}
{"t":{"$date":"2026-12-18T19:36:54.578+00:00"},"s":"W",  "c":"CONTROL",  "id":9068900, "ctx":"initandlisten","msg":"For customers running the current memory allocator, we suggest changing the contents of the following sysfsFile","attr":{"allocator":"tcmalloc-google","sysfsFile":"/sys/kernel/mm/transparent_hugepage/defrag","currentValue":"madvise","desiredValue":"defer+madvise"},"tags":["startupWarnings"]}
{"t":{"$date":"2026-12-18T19:36:54.578+00:00"},"s":"W",  "c":"CONTROL",  "id":8640302, "ctx":"initandlisten","msg":"We suggest setting the contents of sysfsFile to 0.","attr":{"sysfsFile":"/sys/kernel/mm/transparent_hugepage/khugepaged/max_ptes_none","currentValue":511},"tags":["startupWarnings"]}
{"t":{"$date":"2026-12-18T19:36:54.578+00:00"},"s":"W",  "c":"NETWORK",  "id":5123300, "ctx":"initandlisten","msg":"vm.max_map_count is too low","attr":{"currentValue":262144,"recommendedMinimum":408422,"maxConns":204211},"tags":["startupWarnings"]}
{"t":{"$date":"2026-12-18T19:36:54.578+00:00"},"s":"W",  "c":"CONTROL",  "id":8386700, "ctx":"initandlisten","msg":"We suggest setting swappiness to 0 or 1, as swapping can cause performance problems.","attr":{"sysfsFile":"/proc/sys/vm/swappiness","currentValue":60},"tags":["startupWarnings"]}
{"t":{"$date":"2026-12-18T19:36:54.578+00:00"},"s":"I",  "c":"STORAGE",  "id":20320,   "ctx":"initandlisten","msg":"createCollection","attr":{"namespace":"admin.system.version","uuidDisposition":"provided","uuid":{"uuid":{"$uuid":"0b921dd8-99c3-4ea6-b8a8-b133c3dd655e"}},"options":{"uuid":{"$uuid":"0b921dd8-99c3-4ea6-b8a8-b133c3dd655e"}}}}
{"t":{"$date":"2026-12-18T19:36:54.605+00:00"},"s":"I",  "c":"INDEX",    "id":20345,   "ctx":"initandlisten","msg":"Index build: done building","attr":{"buildUUID":null,"collectionUUID":{"uuid":{"$uuid":"0b921dd8-99c3-4ea6-b8a8-b133c3dd655e"}},"namespace":"admin.system.version","index":"_id_","ident":"index-1-7278642709277647313","collectionIdent":"collection-0-7278642709277647313","commitTimestamp":null}}
{"t":{"$date":"2026-12-18T19:36:54.606+00:00"},"s":"I",  "c":"REPL",     "id":20459,   "ctx":"initandlisten","msg":"Setting featureCompatibilityVersion","attr":{"newVersion":"8.0"}}
{"t":{"$date":"2026-12-18T19:36:54.606+00:00"},"s":"I",  "c":"REPL",     "id":5853300, "ctx":"initandlisten","msg":"current featureCompatibilityVersion value","attr":{"featureCompatibilityVersion":"8.0","context":"setFCV"}}
{"t":{"$date":"2026-12-18T19:36:54.606+00:00"},"s":"I",  "c":"NETWORK",  "id":4915702, "ctx":"initandlisten","msg":"Updated wire specification","attr":{"oldSpec":{"incomingExternalClient":{"minWireVersion":0,"maxWireVersion":25},"incomingInternalClient":{"minWireVersion":0,"maxWireVersion":25},"outgoing":{"minWireVersion":6,"maxWireVersion":25},"isInternalClient":true},"newSpec":{"incomingExternalClient":{"minWireVersion":0,"maxWireVersion":25},"incomingInternalClient":{"minWireVersion":25,"maxWireVersion":25},"outgoing":{"minWireVersion":25,"maxWireVersion":25},"isInternalClient":true}}}
{"t":{"$date":"2026-12-18T19:36:54.606+00:00"},"s":"I",  "c":"NETWORK",  "id":4915702, "ctx":"initandlisten","msg":"Updated wire specification","attr":{"oldSpec":{"incomingExternalClient":{"minWireVersion":0,"maxWireVersion":25},"incomingInternalClient":{"minWireVersion":25,"maxWireVersion":25},"outgoing":{"minWireVersion":25,"maxWireVersion":25},"isInternalClient":true},"newSpec":{"incomingExternalClient":{"minWireVersion":0,"maxWireVersion":25},"incomingInternalClient":{"minWireVersion":25,"maxWireVersion":25},"outgoing":{"minWireVersion":25,"maxWireVersion":25},"isInternalClient":true}}}
{"t":{"$date":"2026-12-18T19:36:54.606+00:00"},"s":"I",  "c":"REPL",     "id":5853300, "ctx":"initandlisten","msg":"current featureCompatibilityVersion value","attr":{"featureCompatibilityVersion":"8.0","context":"startup"}}
{"t":{"$date":"2026-12-18T19:36:54.606+00:00"},"s":"I",  "c":"STORAGE",  "id":5071100, "ctx":"initandlisten","msg":"Clearing temp directory"}
{"t":{"$date":"2026-12-18T19:36:54.606+00:00"},"s":"I",  "c":"CONTROL",  "id":6608200, "ctx":"initandlisten","msg":"Initializing cluster server parameters from disk"}
{"t":{"$date":"2026-12-18T19:36:54.606+00:00"},"s":"I",  "c":"CONTROL",  "id":20536,   "ctx":"initandlisten","msg":"Flow Control is enabled on this deployment"}
{"t":{"$date":"2026-12-18T19:36:54.606+00:00"},"s":"I",  "c":"FTDC",     "id":20625,   "ctx":"initandlisten","msg":"Initializing full-time diagnostic data capture","attr":{"dataDirectory":"/data/db/diagnostic.data"}}
{"t":{"$date":"2026-12-18T19:36:54.607+00:00"},"s":"I",  "c":"EXECUTOR", "id":11280000,"ctx":"initandlisten","msg":"Starting thread pool","attr":{"poolName":"deferred writer pool","numThreads":0,"minThreads":0,"maxThreads":1}}
{"t":{"$date":"2026-12-18T19:36:54.607+00:00"},"s":"I",  "c":"EXECUTOR", "id":11280000,"ctx":"initandlisten","msg":"Starting thread pool","attr":{"poolName":"StandaloneThreadPool","numThreads":0,"minThreads":1,"maxThreads":1000000000}}
{"t":{"$date":"2026-12-18T19:36:54.608+00:00"},"s":"I",  "c":"EXECUTOR", "id":11280000,"ctx":"initandlisten","msg":"Starting thread pool","attr":{"poolName":"WaitForMajorityServiceReadThreadPool","numThreads":0,"minThreads":0,"maxThreads":2}}
{"t":{"$date":"2026-12-18T19:36:54.608+00:00"},"s":"I",  "c":"EXECUTOR", "id":11280000,"ctx":"initandlisten","msg":"Starting thread pool","attr":{"poolName":"WaitForMajorityServiceWriteThreadPool","numThreads":0,"minThreads":0,"maxThreads":2}}
{"t":{"$date":"2026-12-18T19:36:54.608+00:00"},"s":"I",  "c":"STORAGE",  "id":20320,   "ctx":"initandlisten","msg":"createCollection","attr":{"namespace":"local.startup_log","uuidDisposition":"generated","uuid":{"uuid":{"$uuid":"2d282175-6f7f-4084-ad09-18bdf5bcc7b9"}},"options":{"capped":true,"size":10485760}}}
{"t":{"$date":"2026-12-18T19:36:54.635+00:00"},"s":"I",  "c":"INDEX",    "id":20345,   "ctx":"initandlisten","msg":"Index build: done building","attr":{"buildUUID":null,"collectionUUID":{"uuid":{"$uuid":"2d282175-6f7f-4084-ad09-18bdf5bcc7b9"}},"namespace":"local.startup_log","index":"_id_","ident":"index-3-7278642709277647313","collectionIdent":"collection-2-7278642709277647313","commitTimestamp":null}}
{"t":{"$date":"2026-12-18T19:36:54.635+00:00"},"s":"I",  "c":"REPL",     "id":6015317, "ctx":"initandlisten","msg":"Setting new configuration state","attr":{"newState":"ConfigReplicationDisabled","oldState":"ConfigPreStart"}}
{"t":{"$date":"2026-12-18T19:36:54.636+00:00"},"s":"I",  "c":"EXECUTOR", "id":11280000,"ctx":"initandlisten","msg":"Starting thread pool","attr":{"poolName":"TTLMonitorMetadataRefresh","numThreads":0,"minThreads":0,"maxThreads":5}}
{"t":{"$date":"2026-12-18T19:36:54.636+00:00"},"s":"I",  "c":"STORAGE",  "id":22262,   "ctx":"initandlisten","msg":"Timestamp monitor starting"}
{"t":{"$date":"2026-12-18T19:36:54.636+00:00"},"s":"I",  "c":"STORAGE",  "id":7333401, "ctx":"initandlisten","msg":"Starting the DiskSpaceMonitor"}
{"t":{"$date":"2026-12-18T19:36:54.637+00:00"},"s":"I",  "c":"EXECUTOR", "id":11280000,"ctx":"initandlisten","msg":"Starting thread pool","attr":{"poolName":"StatsCache","numThreads":0,"minThreads":0,"maxThreads":2}}
{"t":{"$date":"2026-12-18T19:36:54.638+00:00"},"s":"I",  "c":"NETWORK",  "id":23015,   "ctx":"listener","msg":"Listening on","attr":{"address":"/tmp/mongodb-27017.sock"}}
{"t":{"$date":"2026-12-18T19:36:54.638+00:00"},"s":"I",  "c":"NETWORK",  "id":23015,   "ctx":"listener","msg":"Listening on","attr":{"address":"0.0.0.0:27017"}}
{"t":{"$date":"2026-12-18T19:36:54.638+00:00"},"s":"I",  "c":"NETWORK",  "id":23016,   "ctx":"listener","msg":"Waiting for connections","attr":{"port":27017,"ssl":"off"}}
{"t":{"$date":"2026-12-18T19:36:54.638+00:00"},"s":"I",  "c":"CONTROL",  "id":8423403, "ctx":"initandlisten","msg":"mongod startup complete","attr":{"Summary of time elapsed":{"Startup from clean shutdown?":true,"Statistics":{"Set up periodic runner":"0 ms","Set up online certificate status protocol manager":"0 ms","Transport layer setup":"0 ms","Run initial syncer crash recovery":"0 ms","Create storage engine lock file in the data directory":"0 ms","Get metadata describing storage engine":"0 ms","Create storage engine":"271 ms","Write current PID to file":"0 ms","Write a new metadata for storage engine":"10 ms","Initialize FCV before rebuilding indexes":"0 ms","Drop abandoned idents and get back indexes that need to be rebuilt or builds that need to be restarted":"0 ms","Rebuild indexes for collections":"0 ms","Load cluster parameters from disk for a standalone":"0 ms","Build user and roles graph":"0 ms","Set up the background thread pool responsible for waiting for opTimes to be majority committed":"0 ms","Start up the replication coordinator":"0 ms","Ensure the change stream collections on startup contain consistent data":"0 ms","Write startup options to the audit log":"0 ms","Start transport layer":"1 ms","_initAndListen total elapsed time":"347 ms"}}}}
{"t":{"$date":"2026-12-18T19:36:54.639+00:00"},"s":"I",  "c":"CONTROL",  "id":20712,   "ctx":"LogicalSessionCacheReap","msg":"Sessions collection is not set up; waiting until next sessions reap interval","attr":{"error":"NamespaceNotFound: config.system.sessions does not exist"}}
{"t":{"$date":"2026-12-18T19:36:54.639+00:00"},"s":"I",  "c":"STORAGE",  "id":20320,   "ctx":"LogicalSessionCacheRefresh","msg":"createCollection","attr":{"namespace":"config.system.sessions","uuidDisposition":"generated","uuid":{"uuid":{"$uuid":"e6811a8a-4f22-4687-abed-e7206333acbb"}},"options":{}}}
{"t":{"$date":"2026-12-18T19:36:54.681+00:00"},"s":"I",  "c":"INDEX",    "id":20345,   "ctx":"LogicalSessionCacheRefresh","msg":"Index build: done building","attr":{"buildUUID":null,"collectionUUID":{"uuid":{"$uuid":"e6811a8a-4f22-4687-abed-e7206333acbb"}},"namespace":"config.system.sessions","index":"_id_","ident":"index-5-7278642709277647313","collectionIdent":"collection-4-7278642709277647313","commitTimestamp":null}}
{"t":{"$date":"2026-12-18T19:36:54.681+00:00"},"s":"I",  "c":"INDEX",    "id":20345,   "ctx":"LogicalSessionCacheRefresh","msg":"Index build: done building","attr":{"buildUUID":null,"collectionUUID":{"uuid":{"$uuid":"e6811a8a-4f22-4687-abed-e7206333acbb"}},"namespace":"config.system.sessions","index":"lsidTTLIndex","ident":"index-6-7278642709277647313","collectionIdent":"collection-4-7278642709277647313","commitTimestamp":null}}
{"t":{"$date":"2026-12-18T19:36:55.009+00:00"},"s":"W",  "c":"CONTROL",  "id":636300,  "ctx":"ftdc","msg":"Use of deprecated server parameter name","attr":{"deprecatedName":"internalQueryCacheSize","canonicalName":"internalQueryCacheMaxEntriesPerCollection"}}
{"t":{"$date":"2026-12-18T19:36:55.009+00:00"},"s":"W",  "c":"CONTROL",  "id":636300,  "ctx":"ftdc","msg":"Use of deprecated server parameter name","attr":{"deprecatedName":"oplogSamplingLogIntervalSeconds","canonicalName":"collectionSamplingLogIntervalSeconds"}}
{"t":{"$date":"2026-12-18T19:36:55.009+00:00"},"s":"W",  "c":"NETWORK",  "id":23803,   "ctx":"ftdc","msg":"Use of deprecated server parameter 'sslMode', please use 'tlsMode' instead."}
{"t":{"$date":"2026-12-18T19:36:55.009+00:00"},"s":"W",  "c":"CONTROL",  "id":636300,  "ctx":"ftdc","msg":"Use of deprecated server parameter name","attr":{"deprecatedName":"wiredTigerConcurrentReadTransactions","canonicalName":"storageEngineConcurrentReadTransactions"}}
{"t":{"$date":"2026-12-18T19:36:55.009+00:00"},"s":"W",  "c":"CONTROL",  "id":636300,  "ctx":"ftdc","msg":"Use of deprecated server parameter name","attr":{"deprecatedName":"wiredTigerConcurrentWriteTransactions","canonicalName":"storageEngineConcurrentWriteTransactions"}}
```


### 3.4 Інтерактивний контейнер ОС
(виконано в окремому вікні терміналу: docker run -it, команди введено з клавіатури; див. скриншот 4)


## `docker ps -a`

```
CONTAINER ID   IMAGE         COMMAND                  CREATED              STATUS                     PORTS                                     NAMES
36790c6e898b   alpine:3.24   "/bin/sh"                12 seconds ago       Exited (0) 3 seconds ago                                             andrii-os
810e955d5b69   mongo:8.0     "docker-entrypoint.s…"   23 seconds ago       Up 22 seconds              27017/tcp                                 andrii-database
c79ba442927a   caddy:2.11    "caddy run --config …"   About a minute ago   Up About a minute          0.0.0.0:8080->80/tcp, [::]:8080->80/tcp   andrii-webserver
```


### 3.5 Фоновий контейнер і docker exec


## `docker run -d --name andrii-os-d alpine:3.24 sleep infinity`

```
b9ea870e5a2566572dcfeb68e6e1cd31ccac6b66a3c053a00341a9c3542dc773
```


## `docker exec -i andrii-os-d /bin/sh  # ls / ; exit`

```
bin
dev
etc
home
lib
media
mnt
opt
proc
root
run
sbin
srv
sys
tmp
usr
var
```


## `docker ps`

```
CONTAINER ID   IMAGE         COMMAND                  CREATED              STATUS                  PORTS                                     NAMES
b9ea870e5a25   alpine:3.24   "sleep infinity"         1 second ago         Up Less than a second                                             andrii-os-d
810e955d5b69   mongo:8.0     "docker-entrypoint.s…"   24 seconds ago       Up 23 seconds           27017/tcp                                 andrii-database
c79ba442927a   caddy:2.11    "caddy run --config …"   About a minute ago   Up About a minute       0.0.0.0:8080->80/tcp, [::]:8080->80/tcp   andrii-webserver
```


## `docker ps -a`

```
CONTAINER ID   IMAGE         COMMAND                  CREATED              STATUS                     PORTS                                     NAMES
b9ea870e5a25   alpine:3.24   "sleep infinity"         1 second ago         Up Less than a second                                                andrii-os-d
36790c6e898b   alpine:3.24   "/bin/sh"                13 seconds ago       Exited (0) 4 seconds ago                                             andrii-os
810e955d5b69   mongo:8.0     "docker-entrypoint.s…"   24 seconds ago       Up 23 seconds              27017/tcp                                 andrii-database
c79ba442927a   caddy:2.11    "caddy run --config …"   About a minute ago   Up About a minute          0.0.0.0:8080->80/tcp, [::]:8080->80/tcp   andrii-webserver
```


### 3.6 Дослідження


## `docker inspect andrii-webserver`

```
[
    {
        "Id": "c79ba442927a893f80a0fc986e1743807fb19963bfd8f94d8685e39bf5812dd4",
        "Created": "2026-12-18T19:36:05.559198877Z",
        "Path": "caddy",
        "Args": [
            "run",
            "--config",
            "/etc/caddy/Caddyfile",
            "--adapter",
            "caddyfile"
        ],
        "State": {
            "Status": "running",
            "Running": true,
            "Paused": false,
            "Restarting": false,
            "OOMKilled": false,
            "Dead": false,
            "Pid": 1496,
            "ExitCode": 0,
            "Error": "",
            "StartedAt": "2026-12-18T19:36:05.758738868Z",
            "FinishedAt": "0001-01-01T00:00:00Z"
        },
        "Image": "sha256:ba5419d52b77fc3e52d78418342ed27f009d9d36dbae790d12a5dfbbde1b4ab7",
        "ResolvConfPath": "/var/lib/docker/containers/c79ba442927a893f80a0fc986e1743807fb19963bfd8f94d8685e39bf5812dd4/resolv.conf",
        "HostnamePath": "/var/lib/docker/containers/c79ba442927a893f80a0fc986e1743807fb19963bfd8f94d8685e39bf5812dd4/hostname",
        "HostsPath": "/var/lib/docker/containers/c79ba442927a893f80a0fc986e1743807fb19963bfd8f94d8685e39bf5812dd4/hosts",
        "LogPath": "",
        "Name": "/andrii-webserver",
        "RestartCount": 0,
        "Driver": "overlayfs",
        "Platform": "linux",
        "MountLabel": "",
        "ProcessLabel": "",
        "AppArmorProfile": "",
        "ExecIDs": null,
        "HostConfig": {
            "Binds": null,
            "ContainerIDFile": "",
            "LogConfig": {
                "Type": "local",
                "Config": {}
            },
            "NetworkMode": "bridge",
            "PortBindings": {
                "80/tcp": [
                    {
                        "HostIp": "",
                        "HostPort": "8080"
                    }
                ]
            },
            "RestartPolicy": {
                "Name": "no",
                "MaximumRetryCount": 0
            },
            "AutoRemove": false,
            "VolumeDriver": "",
            "VolumesFrom": null,
            "ConsoleSize": [
                0,
                0
            ],
            "CapAdd": null,
            "CapDrop": null,
            "CgroupnsMode": "private",
            "Dns": null,
            "DnsOptions": [],
            "DnsSearch": [],
            "ExtraHosts": null,
            "GroupAdd": null,
            "IpcMode": "private",
            "Cgroup": "",
            "Links": null,
            "OomScoreAdj": 0,
            "PidMode": "",
            "Privileged": false,
            "PublishAllPorts": false,
            "ReadonlyRootfs": false,
            "SecurityOpt": null,
            "UTSMode": "",
            "UsernsMode": "",
            "ShmSize": 67108864,
            "Runtime": "runc",
            "Isolation": "",
            "CpuShares": 0,
            "Memory": 0,
            "NanoCpus": 0,
            "CgroupParent": "",
            "BlkioWeight": 0,
            "BlkioWeightDevice": [],
            "BlkioDeviceReadBps": [],
            "BlkioDeviceWriteBps": [],
            "BlkioDeviceReadIOps": [],
            "BlkioDeviceWriteIOps": [],
            "CpuPeriod": 0,
            "CpuQuota": 0,
            "CpuRealtimePeriod": 0,
            "CpuRealtimeRuntime": 0,
            "CpusetCpus": "",
            "CpusetMems": "",
            "Devices": [],
            "DeviceCgroupRules": null,
            "DeviceRequests": null,
            "MemoryReservation": 0,
            "MemorySwap": 0,
            "MemorySwappiness": null,
            "OomKillDisable": null,
            "PidsLimit": null,
            "Ulimits": null,
            "CpuCount": 0,
            "CpuPercent": 0,
            "IOMaximumIOps": 0,
            "IOMaximumBandwidth": 0,
            "MaskedPaths": [
                "/proc/acpi",
                "/proc/asound",
                "/proc/interrupts",
                "/proc/kcore",
                "/proc/keys",
                "/proc/latency_stats",
                "/proc/sched_debug",
                "/proc/scsi",
                "/proc/timer_list",
                "/proc/timer_stats",
                "/sys/devices/virtual/powercap",
                "/sys/firmware"
            ],
            "ReadonlyPaths": [
                "/proc/bus",
                "/proc/fs",
                "/proc/irq",
                "/proc/sys",
                "/proc/sysrq-trigger"
            ]
        },
        "Storage": {
            "RootFS": {
                "Snapshot": {
                    "Name": "overlayfs"
                }
            }
        },
        "Mounts": [],
        "Config": {
            "Hostname": "c79ba442927a",
            "Domainname": "",
            "User": "",
            "AttachStdin": false,
            "AttachStdout": false,
            "AttachStderr": false,
            "ExposedPorts": {
                "2019/tcp": {},
                "443/tcp": {},
                "443/udp": {},
                "80/tcp": {}
            },
            "Tty": false,
            "OpenStdin": false,
            "StdinOnce": false,
            "Env": [
                "PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin",
                "CADDY_VERSION=v2.11.9",
                "XDG_CONFIG_HOME=/config",
                "XDG_DATA_HOME=/data"
            ],
            "Cmd": [
                "caddy",
                "run",
                "--config",
                "/etc/caddy/Caddyfile",
                "--adapter",
                "caddyfile"
            ],
            "Image": "caddy:2.11",
            "Volumes": null,
            "WorkingDir": "/srv",
            "Entrypoint": null,
            "Labels": {
                "org.opencontainers.image.description": "a powerful, enterprise-ready, open source web server with automatic HTTPS written in Go",
                "org.opencontainers.image.documentation": "https://caddyserver.com/docs",
                "org.opencontainers.image.licenses": "Apache-2.0",
                "org.opencontainers.image.source": "https://github.com/caddyserver/caddy-docker",
                "org.opencontainers.image.title": "Caddy",
                "org.opencontainers.image.url": "https://caddyserver.com",
                "org.opencontainers.image.vendor": "Light Code Labs",
                "org.opencontainers.image.version": "v2.11.9"
            }
        },
        "NetworkSettings": {
            "SandboxID": "f4f74a390181403319cdaa52dc4508a3b00da41798e0ef47f70a32d93e1d28c4",
            "SandboxKey": "/var/run/docker/netns/f4f74a390181",
            "Ports": {
                "80/tcp": [
                    {
                        "HostIp": "0.0.0.0",
                        "HostPort": "8080"
                    },
                    {
                        "HostIp": "::",
                        "HostPort": "8080"
                    }
                ]
            },
            "Networks": {
                "bridge": {
                    "IPAMConfig": null,
                    "Links": null,
                    "Aliases": null,
                    "DriverOpts": null,
                    "GwPriority": 0,
                    "NetworkID": "f0da5695059a1ba31bc6432a5e973504d72aabe634c8b9660347b64352e7007f",
                    "EndpointID": "b1971c401fd9fd1eba1df7decdcf7db79cdda31e7ecd7d22915565f8b35a47c6",
                    "Gateway": "172.17.0.1",
                    "IPAddress": "172.17.0.2",
                    "MacAddress": "b6:5b:d3:65:71:b4",
                    "IPPrefixLen": 16,
                    "IPv6Gateway": "",
                    "GlobalIPv6Address": "",
                    "GlobalIPv6PrefixLen": 0,
                    "DNSNames": null
                }
            }
        },
        "ImageManifestDescriptor": {
            "mediaType": "application/vnd.oci.image.manifest.v1+json",
            "digest": "sha256:fc9cbc100585871d18d4e451cca7021785c90a7006087427ae5ceb3e4efe6424",
            "size": 1917,
            "annotations": {
                "com.docker.official-images.bashbrew.arch": "amd64",
                "org.opencontainers.image.base.digest": "sha256:0f49f331d9212aff11b932863be4eb01cdf962969aa86dab7d1ee21ac6f5f52b",
                "org.opencontainers.image.base.name": "alpine:3.24",
                "org.opencontainers.image.created": "2026-11-05T19:37:03Z",
                "org.opencontainers.image.revision": "d322e6686bbce5622d98a04c84fadd43b5eb8c58",
                "org.opencontainers.image.source": "https://github.com/caddyserver/caddy-docker.git#d322e6686bbce5622d98a04c84fadd43b5eb8c58:2.11/alpine",
                "org.opencontainers.image.url": "https://hub.docker.com/_/caddy",
                "org.opencontainers.image.version": "2.11.9-alpine"
            },
            "platform": {
                "architecture": "amd64",
                "os": "linux"
            }
        }
    }
]
```


## `docker inspect --format '{{.State.Status}} {{.Config.Image}}' andrii-webserver`

```
running caddy:2.11
```


## `docker images`

```
IMAGE         ID             DISK USAGE   CONTENT SIZE   EXTRA
alpine:3.24   f59abe656b69         13MB         3.94MB   U    
caddy:2.11    ba5419d52b77         92MB         25.1MB   U    
mongo:8.0     409c6c0c6251       1.29GB          324MB   U    
```


### 3.7 Завершення роботи з ресурсами


## `docker stop andrii-webserver`

```
andrii-webserver
```


## `docker rm andrii-webserver`

```
andrii-webserver
```


## `docker stop andrii-database andrii-os-d`

```
andrii-database
andrii-os-d
```


## `docker rm andrii-database andrii-os andrii-os-d`

```
andrii-database
andrii-os
andrii-os-d
```


## `docker ps -a`

```
CONTAINER ID   IMAGE     COMMAND   CREATED   STATUS    PORTS     NAMES
```


## `docker rmi caddy:2.11 mongo:8.0 alpine:3.24`

```
Untagged: caddy:2.11
Deleted: sha256:ba5419d52b77fc3e52d78418342ed27f009d9d36dbae790d12a5dfbbde1b4ab7
Untagged: mongo:8.0
Deleted: sha256:409c6c0c62512e19f2b24460e17d5114ed147d555ef4b782d72c902cb816c81c
Untagged: alpine:3.24
Deleted: sha256:f59abe656b692d901e184be3445e084786602108599d2a51d229c0f5a48c71bf
```


## `docker images`

```
IMAGE   ID             DISK USAGE   CONTENT SIZE   EXTRA
```
