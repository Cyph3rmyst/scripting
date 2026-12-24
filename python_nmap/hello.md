# 🛡️ Wargames

## 🎯 Here the fun never ends: We do it the KDM way

> // For the fun, entertainment, for the challenge and for adventure into these systems

## 1. 💻 Bandit

> // terminal dojo - like breathing in Unix

The Bandit wargame is aimed at absolute beginners. It will teach the basics needed to be able to play other wargames.

### Note for beginners

This game, like most other games, is organised in levels. You start at Level 0 and try to “beat” or “finish” it. Finishing a level results in information on how to start the next level. The pages on this website for “Level ” contain information on how to start level X from the previous level. E.g. The page for Level 1 has information on how to gain access from Level 0 to Level 1. All levels in this game have a page on this website, and they are all linked to from the sidemenu on the left of this page.

You will encounter many situations in which you have no idea what you are supposed to do.

**Don’t panic! Don’t give up!**

The purpose of this game is for you to learn the basics. Part of learning the basics is reading a lot of new information. If you’ve never used the command line before, a good first read is this introduction to user commands.

There are several things you can try when you are unsure how to continue:

- First, if you know a command, but don’t know how to use it, try the manual (man page) by entering `man <command>`. For example, `man ls` to learn about the “ls” command. The “man” command also has a manual, try it! When using man, press `q` to quit (you can also use `/` and `n` and `N` to search).
- Second, if there is no man page, the command might be a shell built-in. In that case use the “help ” command. E.g. `help cd`
- Also, your favorite search-engine is your friend. Learn how to use it! I recommend Google.
- Lastly, if you are still stuck, you can join us via chat.

You’re ready to start! Begin with Level 0, linked at the left of this page. Good luck!

---

## 2. 🕸️ Natas

> // Web broken trust boundaries

Natas teaches the basics of server-side web security.

Each level of natas consists of its own website located at `[http://natasX.natas.labs.overthewire.org](http://natasX.natas.labs.overthewire.org)`, where X is the level number. There is no SSH login. To access a level, enter the username for that level (e.g. `natas0` for level 0) and its password.

Each level has access to the password of the next level. Your job is to somehow **obtain that next password and level up**. All passwords are also stored in `/etc/natas_webpass/`. E.g. the password for natas5 is stored in the file `/etc/natas_webpass/natas5` and only readable by natas4 and natas5.

### 🚀 Start here:

> Username: natas0
> Password: natas0
> URL: [http://natas0.natas.labs.overthewire.org](http://natas0.natas.labs.overthewire.org)

### 🛠️ Tools you may find useful to solve this wargame

- A web browser
- curl
- ZAP proxy

---

## 3. 🔑 Krypton

> Security as math defending information

The Krypton wargame.

---

## 4. ⚙️ Leviathan

> Reverse engineering binaries instincts.
> // How does this executable think?

Dare you face the lord of the oceans?

Leviathan is a wargame that has been rescued from the demise of intruded.net, previously hosted on leviathan.intruded.net. Big thanks to adc, morla, and reth for their help in resurrecting this game!

What follows below is the original description of leviathan, copied from intruded.net:

### Summary

- **Difficulty:** 1/10
- **Levels:** 8
- **Platform:** Linux/x86

### Author

Anders Tonfeldt

### Special Thanks

We would like to thank AstroMonk for coming up with a replacement idea for the last level, deadfood for finding a leveljump, and Coi for finding a non-planned vulnerability.

### Description

This wargame doesn't require any knowledge about programming - just a bit of common sense and some knowledge about basic \*nix commands. We had no idea that it'd be this hard to make an interesting wargame that wouldn't require programming abilities from the players. Hopefully we made an interesting challenge for the new ones.

Leviathan’s levels are called `leviathan0`, `leviathan1`, … etc. and can be accessed on `leviathan.labs.overthewire.org` through SSH on port `2223`.

To login to the first level use:

> Username: leviathan0
> Password: leviathan0

Data for the levels can be found in the home directories. You can look at `/etc/leviathan_pass` for the various level passwords.

### 🧠 Concepts and tools you may find useful to solve this wargame

#### Concepts

- Dynamic program analysis - start here
- Static program analysis - redo from here
- Assembly language - use as foundation

#### Tools

- Tools for starting dynamic analysis: `ltrace`, `strace`
- Tools for advanced dynamic (and static) analysis: `gdb`, `gef`, `pwndbg`, `radare2`
- Tools for static analysis: `strings`, `hexdump`, `objdump`, `ghidra`

A note on further progression through OverTheWire wargames: While Leviathan can be solved by pure dynamic analysis, i.e. by just running the programs in some way, and without looking at the insides and the execution in the machine (involving assembly language), those skills are useful for the wargames following Leviathan - be sure to learn them here!

> // learn assembler - Mitnick did too

Think about analyzing malware - you wouldn’t want to run that either.

---

## 5. 🐛 Narnia

> // basic exploitation
> Binary exploitation - a gateway to hacker territory
> Buffer overflows and shellcode

We all have to start somewhere.

Narnia is a wargame that has been rescued from the demise of intruded.net, previously hosted on narnia.intruded.net. Big thanks to adc, morla, and reth for their help in resurrecting this game!

What follows below is the original description of narnia, copied from intruded.net:

### Summary

- **Difficulty:** 2/10
- **Levels:** 10
- **Platform:** Linux/x86

### Author

nite

### Special Thanks

lx_jakal for pointing out a bug that made a level easier =)

### Description

This wargame is for the ones that want to **learn basic exploitation**. You can see the most common bugs in this game and we've tried to make them easy to exploit. You'll get the source code of each level to make it easier for you to spot the vuln and abuse it. The difficulty of the game is somewhere between Leviathan and Behemoth, but some of the levels could be quite tricky.

Narnia’s levels are called `narnia0`, `narnia1`, … etc. and can be accessed on `narnia.labs.overthewire.org` through SSH on port `2226`.

To login to the first level use:

> Username: narnia0
> Password: narnia0

Data for the levels can be found in `/narnia/`.

### 🧠 Concepts and tools you may find useful to solve this wargame

#### Concepts

- Assembly language - read & write!
- Dynamic program analysis - gdb is your best friend!

#### Tools

`gdb`, `gef`, `pwndbg`, `radare2`, `as`, `gcc`, `/etc/motd`, `pwntools`, `ghidra`, `python3`

This wargame requires you to analyze the given source/binary, find an exploit vector and then exploit it. This will most certainly include x86 binary code. Reading and writing x86 assembly skills are strongly recommended. The same applies for tools for static and dynamic analysis. Shellcode creation can be automated to some point with pwntools’ shellcraft module.

> **Note:** You do not want to download and run random shellcode from the internet. It may erase your harddisk or worse. **It is recommended to write your own shellcode!**

---

## 6. 👹 Behemoth

> Intermediate binary exploitation
> CRT @ 2:13 am

_Don’t let behemoth get the better of you._

Behemoth is a wargame that has been rescued from the demise of intruded.net, previously hosted on behemoth.intruded.net.

What follows below is the original description of behemoth, copied from intruded.net:

### Summary

- **Difficulty:** 3/10
- **Levels:** 9
- **Platform:** Linux/x86

### Author

Anders Tonfeldt

### Description

This wargame deals with a lot of regular vulnerabilities found commonly _'out in the wild'_. While the game makes no attempts at emulating a real environment it will teach you how to exploit several of the most common coding mistakes including buffer overflows, race conditions, and privilege escalation.

Behemoth’s levels are called `behemoth0`, `behemoth1`, … etc. and can be accessed on `behemoth.labs.overthewire.org` through SSH on port `2221`.

To login to the first level use:

> Username: behemoth0
> Password: behemoth0

Data for the levels can be found in `/behemoth/`.

---

## 7. 🧠 Utumno

> Advanced binary exploitation + linux internals
> // Less handholding // elf behaviour
> Harder : understanding execution environment deeply

_Are you adequate?_

Utumno is a wargame that has been rescued from the demise of intruded.net.

What follows below is the original description of utumno, copied from intruded.net:

### Summary

- **Difficulty:** 4/10
- **Levels:** 10
- **Platform:** Linux/x86

### Author

Kuba and psi

### Description

This is a regular wargame composed of 10 different levels. It's slightly harder than the previous wargames in the same genre. Actually, it's a lot harder than Leviathan and a bit harder than Behemoth so if you haven't beaten those two you will probably want to do that first.

Utumno’s levels are called `utumno0`, `utumno1`, … etc. and can be accessed on `utumno.labs.overthewire.org` through SSH on port `2227`.

To login to the first level use:

> Username: utumno0
> Password: utumno0

Data for the levels can be found in `/utumno/`.

---

## 8. 🧩 Maze

> Complex exploit navigation:
>
> - patience
> - explanatory analysis
> - deep territories

_Can you find the way out?_

Maze is a wargame that has been rescued from the demise of intruded.net, previously hosted on maze.intruded.net.

What follows below is the original description of maze, copied from intruded.net:

### Summary

- **Difficulty:** 5/10
- **Levels:** 9
- **Platform:** Linux/x86

### Author

beng and capsyl

### Special Thanks

- je for doing the primary beta-testing.
- kuba for beta-testing and ideas.
- psi for level9

### Description

You'll need knowledge of exploitation-techniques, **programming (of course)**, and **reverse-engineering**. We've tried to make the levels tricky and some of them strange, so get ready to use gdb.

Maze’s levels are called `maze0`, `maze1`, … etc. and can be accessed on `maze.labs.overthewire.org` through SSH on port `2225`.

To login to the first level use:

> Username: maze0
> Password: maze0

Data for the levels can be found in `/maze/`.

---

## 9. 🌪️ Vortex

> Networking + low level exploitation + weird systems.
> Custom python scripts
> Extreme underground Unix weird energy

The Vortex wargame is currently composed of 27 levels. Most files you need are in `/vortex/`. Special thanks to the many people who have helped setup and maintain this wargame.

Many thanks to those who have made sure all levels can be played.

---

## 10. 📚 Manpage

> Documentation literacy + Unix philosophy.
> Reading documentation deeply & obsessively.
> Understanding Unix tools.

_Can you RTFM?_

Manpage is a wargame that has been rescued from the demise of intruded.net.

What follows below is the original description of manpage, copied from intruded.net:

### Summary

- **Difficulty:** x/10
- **Levels:** 7
- **Platform:** Linux/x86

### Author

adc

### Description

This game is about breaking some common linux c-programming misconceptions. A good tactic when beginning to audit code for the first time is to read the manpages for pitfalls and unusual behavior. Many of these levels were inspired by the famous work of Ilja.

Manpage’s levels are called `manpage0`, `manpage1`, … etc. and can be accessed on `manpage.labs.overthewire.org` through SSH on port `2224`.

To login to the first level use:

> Username: manpage0
> Password: manpage0

Data for the levels can be found in `/manpage/`.

---

## 11. ⚓ Drifter

> Advanced low level systems interaction
> Into weird syscalls and memory maps, kernel adjustments thinking + systems programming thinking.

Drifter is a wargame along the lines of Vortex.

---

## 12. 🏁 Formula One

> Multistage investigations + lateral thinking
> Hacker puzzle solving
> Exploration

FormulaOne is a wargame that has been rescued from the demise of intruded.net.

FormulaOne’s levels are called `formulaone0`, `formulaone1`, … etc. and can be accessed on `formulaone.labs.overthewire.org` through SSH on port `2232`.

Data for the levels can be found in `/formulaone/`.

The source code for the first level can be accessed by logging in to a wargame hosted on the same server. Your first task is figuring out which wargame that is.

---

## 13. 🧨 Semtex (offline)

> Exploitation lab work
> Old exploit Dev labs
> Local binary experimentation
> Crash analysis

Semtex

`2022-08-16 - semtex offline`

Semtex is offline.

Wargame?

This network is a legal environment where you can learn coding/hacking techniques without destroying anything. You have to solve Semtex 0 to get a username/password for login. Once logged in, you have to make your way from one level to the next, each one containing a small security hole/feature that has been installed for you. Your mission is to find out how to exploit the weakness and **to cause interesting behavior :)**

### Rules?

Well you can do anything you want on this box, code, hack, learn, … its all there for gaining knowledge. Please refrain from DOS attacks of any kind, it ruins the fun of you and of others. As long as you behave, everything is possible.

### Contribute?

This wargame is from the community for the community. If you want to contribute, send a level plus exploit to aton at packetdropped dot org.

Network programming, reverse engineering, buffer overflows, and combinatorial analysis.

Contact: aton at packetdropped dot org

---

## 14. 🏢 HES2010

### 1. Introduction

> --- OverTheWire's HES2010 wargame, released January 2012 ---

This wargame revolves around a company called Dirty-Underwear.com which buys and sells dirty underwear. Your job, very simply, is to break into the server and beat all levels.

> **Hint:** the credentials for the first level can be found by going through the local website. Think like Google!

### 2. How to play ?

First, download the diskimage because it is intended to run locally.

Import the diskimage into your favorite virtualization software. The game is based on Ubuntu, so any virtual hardware supported by Ubuntu should be fine in your virtualization environment.

When booted, the VM configures its network interface with:

> IP 192.168.66.66/24
> gateway 192.168.66.254
> DNS server 8.8.8.8 (Google)

There is no need to give access to the internet to get this VM working.

You can use SSH to login to the VM. For maintenance reasons, there is an account **'otw'** with password **'otw'** with sudo rights to get a root account. This maintenance account is not part of the wargame and should not be used when playing the wargame fairly.

### 3. History of this wargame

This wargame was reachable on `hes2010.labs.overthewire.org`.

With the release of this diskimage, the DNS record has been updated to point to `192.168.66.66`, which is the local IP address of this offline version of the game.

Originally, this wargame was created for the Hackito Ergo Sum 2010 conference in Paris, which was held in April of 2010. Afterwards, the wargame was opened up to any player.

---

## 15. 🕵️ Abraxas

**[RELEASED] Abraxas (HES2011)**

This wargame was introduced at the Hackito Ergo Sum (HES) 2011 conference in Paris and is centered around the fictitious company dildosfromspace.com

The wargame has its own website with the entire backstory. You can find it here.

The following instructions are also included on the diskimage:

**Included file: `instructions.txt**`

### 1. Introduction

The story around this wargame revolves around a secret agent called Agent 7a69.

This agent was recruited to steal a prototype from the factory of a company called Dildo's From Space (DFS). The task, codenamed Job 331, was to be an undercover operation and Agent 7a69 was to act alone. After several months, Agent 7a69 disappeared under mysterious circumstances. All he left was his journal on Job 331.

You are a newly-appointed talented secret agent recruited to continue Agent 7a69's mission. Your mission is the same. It is best that you start with Agent 7a69's logbook which is located at `[http://agent7a69.blogspot.com/](http://agent7a69.blogspot.com/)`. God speed!

> **Note:** a full copy of the logbook can also be found in `/BackgroundStory.pdf` of this diskimage.

### 2. How to play ?

First, download the diskimage because it is intended to run locally.

Import the diskimage into your favorite virtualization software. The game is based on Ubuntu, so any virtual hardware supported by Ubuntu should be fine in your virtualization environment.

When booted, abraxas configures its network interface with:

> IP 192.168.66.66/24
> gateway 192.168.66.254
> DNS server 8.8.8.8 (Google)

There is no need to give access to the internet to get abraxas working.

You can use SSH to login to abraxas. For maintenance reasons, there is an account **'otw'** with password **'otw'** with sudo rights to get a root account.

_This maintenance account is not part of the wargame and should not be used when playing the wargame fairly._

Once the game is running, find the logbook mentioned earlier and read it. Instructions on how to start playing are in there.

---

## 16. 🕶️ Monxla

**[RELEASED] Monxla (HES2012)**

This wargame was introduced at the Hackito Ergo Sum (HES) 2012 conference in Paris and is centered around the fictitious Russian crime family Nasenko.

The following instructions are also included on the livecd:

**Included file: `instructions.txt**`

> --- OverTheWire's Monxla wargame, released November 2012 ---

### 1. Introduction

The story around this wargame is centered around the fictitious Russian crime family Nasenko. You play the role of agent Hipnkewl who received the following letter:

> Hello agent Hipnkewl,
> As head of the cybercrime-fighting unit of the best three-letter agency in the world, I welcome you to the team.
> To demonstrate your skills to the rest of team, we have prepared your first assignment.
> The russian Nasenko family has decided to become a crime family. Being hip and trendy, they have figured out that an online presence is a must in today's world. They have set up a server where they are testing and developing the best and latest cybercrime tools. What they don't know, is that we have already infiltrated their business and have a mole inside their organisation.
> Your job is to locate the information hidden by the mole and use it to take down the Nasenko server. Details about the location of this server will be transmitted once the mission is a go.
> God speed, make us proud!
> Signed,
> Director A.F.

### 2. How to play ?

First, download the wargame live CD because it is intended to run locally.

Create a new virtual machine and boot from the live CD The game is based on Ubuntu, so any virtual hardware supported by Ubuntu should be fine in your virtualization environment.

Once booted, you can use SSH to login to monxla. For maintenance reasons, there is an account **'otw'** with password **'otw'** with sudo rights to get a root account. This maintenance account is not part of the wargame and should not be used when playing the wargame fairly.

Monxla's network settings are configured through DHCP. Log in as user otw and use sudo to find out monxla's assigned IP address to start the game. Alternatively, you may wish to configure your local DHCP server so that monxla receives a fixed IP address.

To start the game, visit monxla with your web browser. Hint: how big is the page you are looking at?

### 3. History of this wargame

This wargame was reachable on `monxla.labs.overthewire.org`.

Originally, this wargame was created for the Hackito Ergo Sum 2012 conference in Paris, which was held from April 12th to April 14th 2012. Afterwards, the wargame was opened up to any player.

---

## 17. ☣️ Kishi

**[RELEASED] Kishi (HES2013 and NSC2013)**

This wargame was introduced at the Hackito Ergo Sum (HES) 2013 and No Such Con (NSC) 2013 conferences in Paris and is centered around the fictictious North-Korean cyberops training facility Kishi.

As of December 2014, the Kishi game has been released to the public and can be downloaded through Vagrant for VirtualBox by typing:

> vagrant init StevenVanAcker/kishi
> vagrant up

Kishi listens on ports `22`, `80` and `2222`, which are forwarded from the VM host through ports `6622`, `6680` and `3322` respectively.

Kishi uses several LXC containers internally, you can access them from the host VM through:

> virsh -c lxc://

The SSH server running on port `2222` can be used to login to kishi itself with username/password `vagrant/vagrant`.

All containers run an SSH server with an admin account with username/password **otw/otw**. These admin accounts are not part of the game and should only be used for setting up or debugging. Change their passwords if you connect the VM to a public network.

To start the game, visit Kishi’s web server on port 80 (or port 6680 of the host).

---
