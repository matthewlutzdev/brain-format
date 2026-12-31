# The .brain format, version 2

Made from [`brain.schema.json`](brain.schema.json), which counts if in doubt. Rules for programs are in the [README](README.md#rules-for-programs).

A date is ISO 8601: `2026`, `2026-12`, `2026-12-30`, or with time and zone, `2026-12-30T09:20:00-06:00`.

## The file

| Field | Type | What it says |
|---|---|---|
| `format` (needed) | string | Which version of this format. Version 2 adds to version 1 and changes nothing in it. `recap.brain/2`, `recap.brain/1` |
| `id` | string | Stays the same when this brain is saved again |
| `name` | string | What you call it |
| `description` | string |  |
| `language` | string | The main language, such as en or pt-BR |
| `timezone` | string | Such as America/Chicago |
| `made_by` | string or object | The program that wrote it |
| `created_at` | date | When this brain was begun |
| `exported_at` | date | When this file was written |
| `agents` | list of agent | Everybody who wrote something in here: people, AI models, agents, apps and tools |
| `brains` | list of object | Separate parts, such as Home and Work. Holds `name`, `description`, `id` |
| `projects` | list of object | Holds `name`, `description`, `brain`, `id`, `status`, `created_at` |
| `memories` (needed) | list of string or memory |  |
| `conversations` | list of conversation | Chats, word for word |
| `files` | list of file | Pictures, sounds, documents and source files |
| `things` | list of object | People, places and things that memories speak of. Holds `id`, `name`, `type`, `also`, `description` |
| `relations` | list of object | Who or what is connected with whom. Holds `subject`, `predicate`, `object`, `not`, `memory`, `since`, `until` |

## Memory

One thing to remember. Only content is needed.

| Field | Type | What it says |
|---|---|---|
| `id` | string | Stays the same when the memory is saved again |
| `content` (needed) | string | One statement that makes sense on its own, or a piece of code |
| `kind` | string | What sort of thing it is. `semantic`, `episodic`, `procedural`, `preference`, `goal`, `project`, `decision`, `code` |
| `topic` | string | Such as work, health, home or coding |
| `aspect` | string | Which side of the person it tells, if it is about who they are. Such as `identity`, `story`, `personality`, `strengths`, `weaknesses`, `culture`, `values`, `morals`, `beliefs`, `faith`, `politics`, `boundaries`, `permissions`, `privacy`, `sensitive`, `communication`, `decisions`, `learning`, `humor`, `people`, `work`, `routines`, `health`, `money`, `goals`, `dreams`, `motivation`, `fears` |
| `tags` | list of string |  |
| `language` | string | Such as en |
| `brain` | string | The name of the brain it belongs to. Left out: the first one |
| `project` | string | The name of a project |
| `status` | string | How sure it is. outdated means it was true once. `confirmed`, `inferred`, `unverified`, `outdated` |
| `confidence` | number |  |
| `importance` | number | 0 is trivial, 1 is vital |
| `sensitivity` | string | Who should be careful with it. `public`, `personal`, `confidential`, `restricted` |
| `pinned` | boolean |  |
| `archived` | boolean |  |
| `keep` | string | short: only for a while. `long`, `short` |
| `date` | date | When it happened or became true |
| `valid_to` | date | When it stopped being true |
| `expires_at` | date | When it may be forgotten |
| `created_at` | date | When it was written down |
| `updated_at` | date |  |
| `by` | string | Who did it: the id of an agent |
| `model` | string | The AI model that wrote it, if one did |
| `source` | object | Where it comes from. Holds `app`, `type`, `url` |
| `from` | object | The exact place that proves it. Holds `conversation`, `message`, `file` |
| `replaces` | string | The id of the memory that this one takes the place of |
| `links` | list of string | The ids of memories that belong with it |
| `files` | list of string | The ids of files that belong to it |
| `things` | list of string | The ids of the things it speaks of |
| `code` | object | Where code comes from. The code itself is the content. Holds `language`, `path`, `repository`, `commit`, `lines` |
| `place` | object | Where it happened. Holds `name`, `latitude`, `longitude` |
| `history` | list of object | What it said before, oldest first. Holds `content`, `at`, `by`, `reason` |

## Agent

Somebody who writes: a person, an AI model or a program

| Field | Type | What it says |
|---|---|---|
| `id` (needed) | string | What by refers to |
| `type` (needed) | string | Who is it?. `person`, `assistant`, `agent`, `app`, `tool` |
| `name` | string |  |
| `provider` | string | Such as Anthropic, OpenAI or Ollama |
| `model` | string | Such as llama3.2 |
| `version` | string |  |
| `parent` | string | The agent that started this one |

## Conversation

One chat

| Field | Type | What it says |
|---|---|---|
| `id` | string |  |
| `title` | string |  |
| `date` | date | When it began |
| `ended_at` | date |  |
| `brain` | string |  |
| `project` | string |  |
| `topic` | string |  |
| `tags` | list of string |  |
| `summary` | string |  |
| `source` | string | The app it took place in, such as ChatGPT |
| `url` | string |  |
| `model` | string | The model that answered, unless a message says otherwise |
| `language` | string |  |
| `sensitivity` | string | Who should be careful with it. `public`, `personal`, `confidential`, `restricted` |
| `continues` | string | The id of the chat it goes on from |
| `messages` (needed) | list of message |  |

## Message

One message

| Field | Type | What it says |
|---|---|---|
| `id` | string |  |
| `role` (needed) | string | user is the person, assistant is the AI. `user`, `assistant`, `system`, `tool` |
| `text` | string | What was said. Code stands between ``` lines |
| `at` | date | When it was said |
| `by` | string | Who did it: the id of an agent |
| `model` | string | The model that wrote it |
| `reply_to` | string | The id of the message it answers |
| `files` | list of string | The ids of pictures and files in it |
| `tool_calls` | list of object | Tools that the AI used. Holds `id`, `name`, `input`, `output` |
| `tokens` | object | Holds `input`, `output` |

## File

A picture, sound, document or source file. path, data or url says where it is

| Field | Type | What it says |
|---|---|---|
| `id` (needed) | string | What files refers to |
| `name` | string | Such as garden.jpg |
| `type` | string | The media type, such as image/jpeg |
| `path` | string | Where it is in the ZIP, such as files/garden.jpg |
| `data` | string | The file itself in Base64. Handy for something small without a ZIP |
| `url` | string | Where it is on the web, if it is not in here |
| `sha256` | string | To check that it is undamaged |
| `size` | number | In bytes |
| `alt` | string | What it shows, in words. An AI that cannot see reads this |
| `text` | string | The words in it: a transcript, or what is written in the picture |
| `date` | date | When it was taken or made |
| `by` | string | Who did it: the id of an agent |
| `width` | number |  |
| `height` | number |  |
| `seconds` | number | How long it plays |
| `code` | object | Where code comes from. The code itself is the content. Holds `language`, `path`, `repository`, `commit`, `lines` |
| `place` | object | Where it happened. Holds `name`, `latitude`, `longitude` |
