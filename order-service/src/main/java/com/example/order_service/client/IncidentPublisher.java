package com.example.order_service.client;

import java.time.Instant;
import java.util.Map;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Component;
import org.springframework.web.client.RestClient;

@Component
public class IncidentPublisher {
	
	private final Logger log = 
			LoggerFactory.getLogger(IncidentPublisher.class);
	
	 private final RestClient restClient;
	 
	
	public IncidentPublisher(
			RestClient.Builder builder,
            @Value("${incident.analyzer.url}") String analyzerUrl) {
		 this.restClient = builder
	                .baseUrl(analyzerUrl)
	                .build();
	}
	
	public void publish(String errorCode, String message, String correlationId) {
		Map<String, Object> payload = Map.of(
				"service", "order-service",
				"error_code", errorCode,
				"message", message,
				"correlation_id", correlationId,
				"timestamp", Instant.now().toString()
				);
		
		try {
			restClient.post()
            .uri("/incidents")
            .body(payload)
            .retrieve()
            .toBodilessEntity();

    log.info("Incident sent to AI Analyzer. errorCode={}",
            errorCode);
		}catch(Exception ex) {
			log.error("Failed to publish incident to AI Analyzer",
                    ex);
		}
	}
}
