-- SELECT * FROM [dbo].[ResourceMasterData];

-- SELECT * FROM [dbo].[TablePrettyNames] WHERE table_name = 'ResourceMasterData';

-- Add additional 4 Open and Close times in [dbo].[ResourceMasterData] table.
ALTER TABLE [dbo].[ResourceMasterData]
ADD 
[open_from_2] CHAR(8),
[open_to_2] CHAR(8),
[open_from_3] CHAR(8),
[open_to_3] CHAR(8),
[open_from_4] CHAR(8),
[open_to_4] CHAR(8),
[open_from_5] CHAR(8),
[open_to_5] CHAR(8);

-- Update [dbo].[ResourceMasterData] table additional Open/Close times with default data '00:00:00'
UPDATE [dbo].[ResourceMasterData] 
SET 
open_from_2 = '00:00:00', 
open_to_2 = '00:00:00',
open_from_3 = '00:00:00', 
open_to_3 = '00:00:00',
open_from_4 = '00:00:00', 
open_to_4 = '00:00:00',
open_from_5 = '00:00:00', 
open_to_5 = '00:00:00';

-- Insert newly added [dbo].[ResourceMasterData] table additonal Open/Close times display column header data into [dbo].[TablePrettyNames] table.
INSERT INTO [dbo].[TablePrettyNames] (table_name, column_name, pretty_name) VALUES ('ResourceMasterData', 'open_from_2', 'Opening Time 2');
INSERT INTO [dbo].[TablePrettyNames] (table_name, column_name, pretty_name) VALUES ('ResourceMasterData', 'open_to_2', 'Closing Time 2');
INSERT INTO [dbo].[TablePrettyNames] (table_name, column_name, pretty_name) VALUES ('ResourceMasterData', 'open_from_3', 'Opening Time 3');
INSERT INTO [dbo].[TablePrettyNames] (table_name, column_name, pretty_name) VALUES ('ResourceMasterData', 'open_to_3', 'Closing Time 3');
INSERT INTO [dbo].[TablePrettyNames] (table_name, column_name, pretty_name) VALUES ('ResourceMasterData', 'open_from_4', 'Opening Time 4');
INSERT INTO [dbo].[TablePrettyNames] (table_name, column_name, pretty_name) VALUES ('ResourceMasterData', 'open_to_4', 'Closing Time 4');
INSERT INTO [dbo].[TablePrettyNames] (table_name, column_name, pretty_name) VALUES ('ResourceMasterData', 'open_from_5', 'Opening Time 5');
INSERT INTO [dbo].[TablePrettyNames] (table_name, column_name, pretty_name) VALUES ('ResourceMasterData', 'open_to_5', 'Closing Time 5');

-- RUN BELOW STATEMENTS TO REVERT THE DATA IF REQUIRED.
-- DELETE ADDED COLUMNS IN [dbo].[ResourceMasterData] TABLE.
--ALTER TABLE [dbo].[ResourceMasterData]
--DROP COLUMN 
--[open_from_2],
--[open_to_2],
--[open_from_3],
--[open_to_3],
--[open_from_4],
--[open_to_4],
--[open_from_5],
--[open_to_5];

-- DELETE ADDED ROWS IN [dbo].[TablePrettyNames] TABLE.
--DELETE FROM [dbo].[TablePrettyNames] WHERE table_name='ResourceMasterData' and column_name='open_from_2';
--DELETE FROM [dbo].[TablePrettyNames] WHERE table_name='ResourceMasterData' and column_name='open_to_2';
--DELETE FROM [dbo].[TablePrettyNames] WHERE table_name='ResourceMasterData' and column_name='open_from_3';
--DELETE FROM [dbo].[TablePrettyNames] WHERE table_name='ResourceMasterData' and column_name='open_to_3';
--DELETE FROM [dbo].[TablePrettyNames] WHERE table_name='ResourceMasterData' and column_name='open_from_4';
--DELETE FROM [dbo].[TablePrettyNames] WHERE table_name='ResourceMasterData' and column_name='open_to_4';
--DELETE FROM [dbo].[TablePrettyNames] WHERE table_name='ResourceMasterData' and column_name='open_from_5';
--DELETE FROM [dbo].[TablePrettyNames] WHERE table_name='ResourceMasterData' and column_name='open_to_5';
