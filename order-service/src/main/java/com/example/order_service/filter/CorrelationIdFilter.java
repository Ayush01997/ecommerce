package com.example.order_service.filter;

import java.io.IOException;
import java.util.UUID;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.slf4j.MDC;
import org.springframework.stereotype.Component;
import org.springframework.web.filter.OncePerRequestFilter;

import jakarta.servlet.FilterChain;
import jakarta.servlet.ServletException;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;

@Component
public class CorrelationIdFilter extends OncePerRequestFilter {
	
	private static final Logger log =
	        LoggerFactory.getLogger(CorrelationIdFilter.class);

	@Override
	protected void doFilterInternal(HttpServletRequest request, HttpServletResponse response, 
			FilterChain filterChain)
			throws ServletException, IOException {
		// TODO Auto-generated method stub
		
		 String correlationId = UUID.randomUUID().toString();
		 log.info("Correlation filter executed. correlationId={}", correlationId);
		 MDC.put("correlationId", correlationId);
	        response.setHeader("X-Correlation-ID", correlationId);

	        try {
	            filterChain.doFilter(request, response);
	        } finally {
	            MDC.remove("correlationId");
	        }
		
	}

	
}
