
CREATE DATABASE spotper
ON PRIMARY
  ( NAME = 'SpotPer_Primary', 
  FILENAME = '/var/opt/mssql/data/SpotPer_Primary.mdf'),
FILEGROUP spot_fg01 
  ( NAME = 'SpotPer_Data1', 
  FILENAME = '/var/opt/mssql/data/SpotPer_Data1.ndf'),
  ( NAME = 'SpotPer_Data2', 
  FILENAME = '/var/opt/mssql/data/SpotPer_Data2.ndf'),
FILEGROUP spot_fg02 
  ( NAME = 'SpotPer_Data3', 
  FILENAME = '/var/opt/mssql/data/SpotPer_Data3.ndf')
LOG ON
  ( NAME = 'SpotPer_Log', FILENAME = '/var/opt/mssql/data/SpotPer_Log.ldf');
GO


