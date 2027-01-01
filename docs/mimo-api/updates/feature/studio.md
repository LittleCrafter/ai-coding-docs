# Xiaomi MiMo Studio

## V3.4.8（2026-12-17）

- Support hiding the problem-solving and Q&A entry of MiMo Chat during the postgraduate entrance examination preparation period

- Added new risk control capability for malicious requests in MiMo Chat

- Optimize the bottom position for scrolling down in the chat area across all platforms to expand the visible range of conversation content

- Fixed the issue where an incorrect prompt was displayed when the account was in a banned state

- Fixed the issue with abnormal slider interaction when clicking to expand the sidebar on all platforms

## V3.4.7（2026-12-03）

- Support all platforms to remember the content entered by the user in the input box under the non-logged-in state, when switching the entry, and in the input box for creating a new conversation.

- Supports Html expand/collapse for MiMo Chat share page

## V3.4.6（2026-11-26）

- **New timbre library capabilities are added, supporting the generation of personal timbres in VoiceDesign and VoiceClone, which can be directly used in TTS models, along with convenient functions such as secondary creation, bookmarking, editing and search.** 

- **Added the function of minor account identification and usage restrictions, and improved the preliminary capability of minor protection**

- Add entry-level guidance for new feature launches

- Optimize the query performance of UltraSpeed historical conversations

- Optimize the risk control capability of the MiMoChat conversation entry

- Optimized the display position of multi-turn conversation guidance, adjusting it to the right side to avoid accidental wake-up caused by hover

- Optimized the display policy for the user upgrade entry button, which will only be displayed when entering the MiMoClaw entry to avoid ambiguity.

- Optimize the third-party service authentication capability with Kingsoft Docs

## V3.4.5（2026-11-12）

- **Newly added features in the Dialog Management efficiency improvement series**: quick navigation for multi-turn dialogs, pinned dialogs, hover-triggered support for collapsed left navigation, fixed-height output for overly long Queries, etc. , to enhance user experience in Dialog Management

- **New HTML display series efficiency improvement features**: support quick acquisition of HTML result cards, and support convenient buttons such as expand and collapse

- **Added a series of new multimodal file input features**: supporting file upload progress tracking, dynamic layout switching for input boxes, and file preview functionality for input boxes

- **Fixed a series of file download issues:** 

   - Firefox clicking download causes the entire page to reload

   - Fix the issue where Edge directly jumps to preview doc/docx files instead of triggering a download when opened

   - Fixed the issue where attachments and TTS audio cannot be downloaded on iPad Safari / Chrome

   - Fixed the issue where. doc files were renamed to. docx after multimodal file download

   - Fixed the issue where clicking "Download" on a showcase image only opens it instead of saving it

- **Fixed file preview issue:** Resolved the white screen problem when previewing Office/PDF files in Edge; now a clear prompt will be displayed when preview is unavailable

- **Fixed a series of issues related to dialogue and content**

   - When copying the reply, the content of the thinking process will no longer be included

   - Fixed the rendering issues where Code Block content escaped into plain text and fences were not properly closed

   - Uniform semantic hierarchy styles shall be applied to all message area titles

   - Restore the horizontal scrollbar on the right side of long code content

   - Auto-follow to the bottom is restored during streaming output, eliminating the need for manual swipe-up gestures

- **Fix a series of issues related to uploading and shooting**

   - Unified the standard for the upload quantity quota, and fixed the issue where online shooting/recording was incorrectly blocked after media files had been uploaded

   - When a video exceeds both the size limit and the duration limit simultaneously, the complete prompt will display all the reasons for the failure.

   - Fixed the issue where the camera was not released when the shooting popup was closed before the preview finished loading

   - The size of landscape photos matches the preview screen.

- **Fix a series of issues related to conversation sharing and history records**

   - Any completed historical message in a multi-turn conversation can be shared

   - Fixed the issue where the delete button scrolls out of the viewport and becomes inoperable after batch selecting historical conversations

- **Fix a series of issues with the speech model**

   - Fixed the issue where the duration of the ASR sample audio is displayed as 0 and the Progress Bar cannot advance

   - Fix the issue where audio playback is repeatedly interrupted by polling during TTS review

## V3.4.4（2026-11-05）

- New MiMoStudio User Revocation and Data Deletion

- Optimize the interface logic of adding a signature mechanism to the feedback interface

## V3.4.3（2026-11-29）

- Added the feature to remember input box information after login

- Optimize the historical code of the Livekit real-time voice chat function

- Fixed multiple HTML rendering and display issues

## V3.4.2（2026-10-22）

- Added: In the VoiceClone experience, inform users of the purpose for which uploaded voiceprint sensitive information is used to safeguard your Right to be informed

- Newly added: Audio input now supports more formats, and is adapted for parsing across more browsers and devices

- Optimize the prompts for the MiMo Chat system

- Fixed the issue of tool call failure caused by incorrect toolcalls format

- Optimized the style specifications and operation procedures of user agreement pop-ups to make the authorization experience clearer and more consistent

- Optimized the word-by-word display effect of the model output, delivering a smoother and more natural reading experience

- Fixed the compatibility issue between the video recording and photo capture buttons

- Fixed the issue where conversation titles were cleared due to account IP Address adjustments

## V3.4.1（2026-10-15）

- **Newly added MiMo Chat multi-round search capability**: supports multi-round and in-depth online retrieval, provides more sufficient information support for model inference, and improves the accuracy of results

- Optimize the display adaptation of product pages for fold-screen devices and sharing scenarios to enhance the browsing experience across different screens and scenarios

## V3.4.0（2026-09-21）

- **Added entry for UltraSpeed high-speed inference model: flagship capabilities, ultra-fast response.** 

- **New MiMo V2.6 model experience available**

   - It supports the MiMo Chat module to experience the mimo-v2.6-flash and mimo-v2.6-pro models for dialogue, and is compatible with multimodal visual understanding functions.

   - showcase and display interaction upgrade

   - Optimize system prompts

- Added a new version update entry to record product iteration details

- Fix some security vulnerabilities

## V3.3.3（2026-08-27）

- Optimize the playback visualization animation effects for audio generation

- Optimize the shareable logic of sessions

- Fixed the display icon for dialogue consumption

## V3.3.2（2026-08-13）

- Optimize the security protection of file links across all platforms, enhance the link security of uploaded and conversation-generated files, and further safeguard file privacy

- Optimize the recognition accuracy of mixed-modal uploads

## V3.3.1（2026-08-11）

- Added login status synchronization for all MiMo web-based products, covering MiMo Studio / MiMo Claw / MiMo Platform / MiMo UltraSpeed / official homepage

- Optimize the identification of online search intentions and optimize brand identification strategies

- Adjust the call logic of content moderation

- Optimize the scrolling interactive display of the conversation directory in the two areas of claw and chat

## V3.3.0（2026-07-23）

- Full-platform UI redesign: Two visual styles, "Rational Humanistic" and "Dark Tech", are provided to create an AI service experience that is closer to users

   - Open Platform Redirection: Unifying Brand Recognition and Visual Consistency

   - Speech Model Module: Making AI Avatars More Approachable

   - Multimodal Interaction Page: Improving the Quality of Interaction Details

   - Integrated settings page for a cleaner interface

- Optimize the display strategy of new arrival pop-up banners to reduce interference to users

- Fix the display logic of the multimodal Showcase

## V3.2.0（2026-07-05）

- New MiMo ASR model experience module added

- Optimize the showcase interaction experience of 4 voice modules

- Optimize the audio speech selection and recognition strategy

- Added audio download security generation prompt splicing, and optimized the blank time to make the splicing smoother

## V3.1.3（2026-06-07）

- Optimize file upload and extend support for doc/docx formats

- Temporarily disable the photo-based problem-solving function (during the National College Entrance Examination and Senior High School Entrance Examination period)

- Retire the MiMo-V2.0 series models and their dependent capabilities

- Update domestic network-connected data vendors

## V3.1.2（2026-05-14）

- Optimize the logic for sorting and displaying conversation history

- Optimize the platform rate limiting strategy

- Optimize file parsing and validation logic

- Fixed the issue where an error occurs when sharing to continue a conversation

- Fixed the issue with sharing session permissions

## V3.1.1（2026-05-11）

- New voice download function, supporting one-click export of audio generated by 3 voice large models

- Adjust the timbre descriptions and broadcast text caps of 3 voice large language models, and expand both to 1024 characters

- Optimize platform entry records to remember the last selection used

- Optimize the Cantonese broadcast effect of TTS

- Optimize security hardening and operation documents

## V3.1.0（2026-04-24）

- Full-platform update for the MiMo V2.5 series models

- Supports experience of 3 voice models

   - Speech Generation Model: 8 Premium Voices, Multiple Broadcast Modes

   - Timbre Design Model: Supports long-text timbre description, and newly adds AI-optimized style description and broadcast text

   - Timbre Cloning Model: Supports online recording and local file upload, enabling one-click timbre cloning

   - Supports Chinese-English bilingualism, and is compatible with PC and mobile devices

- Added a platform operation banner for the promotion of new releases on the platform

- Update the legal privacy agreement and supplement the voice-generated content

## V3.0.1（2026-04-17）

- Fix the display logic of the user agreement popup

- Fixed the issue caused by the adjustment of the internal gateway domain name

## V3.0.0（2026-04-08）

Added the MiMo-V2-TTS model experience module to facilitate quick testing of the model's text-to-speech broadcasting capabilities

- Four-mode voice broadcast

- Display Adaptation: Dark/Light Theme Colors, Chinese/English, PC/Mobile Devices

- Operations Feedback: TTS User Communication Portal & Exclusive User Group

- Content Security: Enhanced review with newly added input

## V2.0.0（2026-03-19）

- Added the experience module for the first new flagship model MiMo-V2-Pro

- Newly added experience module for the visual understanding model MiMo-V2-Omni

   - Support multi-modal input

   - It supports application scenarios such as multilingual translation, photo-based problem solving, and smart photo question answering.

   - Support multi-modal file upload

## V1.3.3（2026-03-02）

- Fixed issues such as the differentiation of account ban status

## V1.3.2（2026-02-26）

- Update the filing number of Xiaomi MiMo model service, the webpage announcement of the Cyberspace Administration of China and other relevant information

## V1.3.1（2026-02-05）

- Retain user input content when switching login status

- Fixed the issue where Safari browser does not trigger interaction when switching between Chinese and English languages

## V1.3.0（2025-01-30）

- Added file upload function

   - This function does not support internet connectivity when in use.

   - Supported formats: TXT, PDF, JPG, JPEG, PNG  

   - Scope of Application: Domestic and overseas (Chinese-English compatible), PC and mobile terminals (adapted)

## V1.2.2（2025-01-13）

- Optimized the timeout fallback logic for crawler services, resolving issues such as failed paper parsing

## V1.2.1（2025-01-09）

- New convenient code display features: support for sticky code copy button, fixed-height display, download, zoom, and toggle view

- Add a fallback logic for intent recognition timeout

## V1.2.0（2025-01-07）

- New web page parsing and crawler: support for obtaining more web page information, such as arXiv papers

- Fixed the issue where only the currently selected generated content is shared during regeneration

- Optimize the display of dark theme for editing queries

## V1.1.2（2025-12-26）

- New query editing function: Supports users to re-edit and resend sent queries to improve chat efficiency

- Optimize the regenerate function: Optimize the logic for regenerating based on the latest round of query in multi-turn conversations

## V1.1.1（2025-12-24）

- Optimize the display of user prompts for rate limiting

- Added support for line break input on mobile devices

- One-click copy for newly added Xiaomi ID

## V1.1.0（2025-12-20）

- New context management capability: Token prediction and truncation strategies launched based on single-turn and historical multi-turn inputs

- Optimized Deep Thinking: Automatically determine whether to enable deep thinking based on user input

## V1.0.2（2025-12-19）

- Optimize the web search capability: automatic web connection judgment, optimized filtering and re-ranking strategies, and newly added intent recognition and moderation strategies

- Fix the review processing logic

## V1.0.1（2025-12-18）

- Adjust the platform's positioning copy and display logic to more accurately describe the product positioning and AI compliance

- Added code to support serial number display

## V1.0.0（2025-12-17）

**Global Launch of Xiaomi MiMo Studio**

- Model experience: Support MiMo-V2-Flash model experience

- Dialog Management: Supports basic management capabilities such as conversation search, renaming, and deletion

- Safety Management and Control: Supports content security review at the conversation level and security risk control capabilities at the account level

- User Settings: support functions including account login and logout, operation communication, user and privacy agreements, as well as filing information of large models and products, etc.

- Display interaction: supports 2 theme colors, and is adapted for display in scenarios including mobile devices, global English, SVG, and code display preview

- Platform Interconnection: Supports the jump entry between Platform and Studio platforms as well as account status synchronization
