CREATE TABLE codigos_vinculacion (
  codigo_hash  CHAR(64)   PRIMARY KEY,
  cli_cod      VARCHAR(8) NOT NULL
);

CREATE TABLE vinculaciones (
  session_hash CHAR(64)    PRIMARY KEY,
  cli_cod      VARCHAR(8)  NOT NULL,
  vinculado_en TIMESTAMPTZ NOT NULL DEFAULT now()
);

INSERT INTO codigos_vinculacion (codigo_hash, cli_cod) VALUES
  ('394e36b6b491e184e64cb7cb1bbcf1352a5bb7aef0817449336c76035d43fae2', 'C001'),
  ('afa26caaf8e6b669fdeb2ba06efb805310c2e84f1f1de4f2014461eba21cf25e', 'C002'),
  ('2abd4e7548739fdb341edf6c94a233df3ba4dbcffa5c1e3fd77f6fc670421989', 'C003'),
  ('cb9346a16722ddb4a3e0d751203aa19879c4904f3d315dc0106fa716ac5d5ca7', 'C004'),
  ('5e3ab6d9e734b9e247d94725c647b30628808d4b8b52f316a9c4706e393c7056', 'C005'),
  ('ef90a5c7f76b958fe86d7e9b0382a09f3ea32d03f3215090672deff1f5b1aca5', 'C006'),
  ('b9e7a20566d1d96f32a2ead86fcb54d396e58ed9f32665fec92934dad551bf8c', 'C007'),
  ('dfce532c7baf0dde22c56e018444ad29a745d71b79e8c05ca01a00dd897efd91', 'C008');
