# Day 2:

### Authentication:
It answers question like who are you by using MFA, email passwords and use protocols like OpenID Connect, SAML, WebAuthn. Uses 401 unauthenticated error. It prevents unauthenticated access to websites. 

So if i am not loggged in as a user and i will not be able to access the endpoint at all

### Authorization:
It answers question like what you are allowed to perform(which actions), It uses Role Based Access Control (RBAC) and Attribute Based Access COntrol(ABCA). this is used for more granular control for policies, users can only allowed to change their actions. It uses 403 Forbiddedn Error. 

## Chat Abuse cases for the endpoint

### Unrestricted Resource Consumption

- Attacker's capability: Easily attackable becasaue most api's don't have rate limit when certain request lead to resources etc
- The Exact Request of Attacker:  Sending multiple batch requests continously to bypass the mechanism
- The expected Secure Behaviour: put a hard rate limit, throttling, maximum data cap that can sent for that endpoint 
- The Impact if unmitigated: It can lead to the resources startvation and or sudden increase of operational cost and many times other credible users not able to access that endpoint

### Broken Authentication
- Attacker's capability: Easy becasue authentication is exposed to everyone.
- The Exact Request of Attacker: credential stuffing, guessing weak passwords, etc
- The expected Secure Behaviour: attackers not able to stuffing credtials, hard to guess passwortds, MFA security
- The Impact if unmitigated: attackers can get the complete data related to user, history, passwords, emails, perform operations which belongs to other users becasue system do not know who is performing these

### Broken Object Level Autherization(BOLA):
- Attacker's capability: Eesy to attack
- The Exact Request of Attacker: they can get the related data from endpoint by exploiting the object's request
- The expected Secure Behaviour: unable to access other users' data, not easily detecteable ids
- The Impact if unmitigated: the complete loss of data of a user just by having the object id and attacker can get complete control of account. 


## Live Failures:
- Misconfigured Model tag : Not found 404 error 
- Ollama.service deamon stopped : got request error at endpoint (got same from unsupported HTTP request)
- Empty Input : At empty input it never ran request(add this feature later)
- Oversized Input : got warning for oversized text