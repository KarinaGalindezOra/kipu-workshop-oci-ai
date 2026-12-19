-- Guided solution: install only in your assigned participant schema after backup.
CREATE OR REPLACE FUNCTION FIND_RELATED_REQUESTS(p_payment_id VARCHAR2)
RETURN CLOB AUTHID CURRENT_USER IS
  l_payload CLOB;
BEGIN
  SELECT JSON_OBJECT(
    'requests' VALUE COALESCE(
      JSON_ARRAYAGG(
        JSON_OBJECT(
          'request_id' VALUE request_id,
          'idempotency_key' VALUE idempotency_key,
          'payload_hash' VALUE payload_hash
        )
        ORDER BY request_id
        RETURNING CLOB
      ),
      TO_CLOB('[]')
    ) FORMAT JSON
    RETURNING CLOB
  )
  INTO l_payload
  FROM WS3_REQUESTS
  WHERE payment_id = p_payment_id;

  RETURN WS3_TRACE('find_related_requests',p_payment_id,l_payload);
END;
/
