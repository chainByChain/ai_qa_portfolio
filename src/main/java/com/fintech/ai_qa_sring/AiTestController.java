package com.fintech.ai_qa_sring;

import  org.springframework.ai.chat.client.ChatClient;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/ai")
public class AiTestController {


    private final ChatClient  chatClient;

    public AiTestController(ChatClient.Builder builder){
        this.chatClient = builder.build();
    }


    @PostMapping("/ask")
    public String ask(@RequestBody String question){

        return  chatClient.prompt()
                .user(question)
                .call()
                .content();
    }
}





